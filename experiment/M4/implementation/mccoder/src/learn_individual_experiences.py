"""Experimental per-experience review of an existing task-level extraction.

Splitting is deterministic, not a new model extraction. Each child keeps its
own evidence, bounded corrections and final decision. Accepted children are
saved immediately; a rejected sibling cannot invalidate them. This module
does not publish a vector library or evaluate retrieval.
"""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor, as_completed
from copy import deepcopy
from hashlib import sha256
import json
import os
from pathlib import Path
import tempfile
from threading import RLock

from experiment.M4.implementation.mccoder.base_m2.training_trajectories import write_json, file_hash, validate_learning_model
from .learn_m2_trajectories import (
    distill_task, prepare_context, inspect_annotation, _source_context_identity,
    production_client, DEFAULT_LEARNING_MAX_TOKENS,
)
from .experience_review import DEFAULT_REVIEW_MAX_CALLS, MIN_REVIEW_MAX_CALLS

MAX_EXPERIENCE_WORKERS=8
DEFAULT_EXPERIENCE_WORKERS=MAX_EXPERIENCE_WORKERS


def _atomic_write_json(path,value):
    """Readers see a complete old or new snapshot, never a partial write."""
    path=Path(path)
    temporary=None
    try:
        with tempfile.NamedTemporaryFile(mode='w',encoding='utf-8',dir=path.parent,
                prefix=f'.{path.name}.',suffix='.tmp',delete=False) as output:
            temporary=Path(output.name)
            json.dump(value,output,ensure_ascii=False,indent=2)
            output.write('\n')
        os.replace(temporary,path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def prepare_individual_experiences(task, source_attempt, *, max_input_bytes=180000):
    """Validate the original response and every split scope before any call."""
    source_attempt=Path(source_attempt)
    request=json.loads((source_attempt/'request.json').read_text())
    response=json.loads((source_attempt/'response.json').read_text())
    context,_=prepare_context(task,max_input_bytes)
    if _source_context_identity(request['input'])!=_source_context_identity(context):
        raise ValueError('Saved candidate belongs to a different task or source')
    annotation,normalizations,validation=inspect_annotation(response.get('content'),response.get('finish_reason'),
                                                           context,task['sessions'][0]['records'])
    if not validation['valid'] or not annotation['routes']:
        raise ValueError('Per-experience review requires a nonempty, hard-valid original candidate')
    source_hash=sha256(json.dumps(annotation,sort_keys=True).encode()).hexdigest()
    children=[]
    for index,route in enumerate(annotation['routes']):
        scope={'original_route_index':index,'source_candidate_sha256':source_hash,
               'source_route_sha256':sha256(json.dumps(route,sort_keys=True).encode()).hexdigest(),
               'original_question':route['question']}
        child_context,preflight=prepare_context(task,max_input_bytes,experience_scope=scope)
        if not preflight['input_ready'] or not preflight['implementation_ready']:
            raise ValueError('Single-experience preflight is not ready')
        children.append({'experience_index':index,'scope':scope,'annotation':{'routes':[route]},
                         'context':child_context,'preflight':preflight})
    return {'source_request_sha256':file_hash(source_attempt/'request.json'),
            'source_response_sha256':file_hash(source_attempt/'response.json'),
            'source_candidate_sha256':source_hash,'normalizations':normalizations,'children':children}


def distill_task_by_experience(task, source_attempt, folder, *, spec, row,
        client_factory=production_client, review_client_factory=None,
        max_tokens=DEFAULT_LEARNING_MAX_TOKENS,max_input_bytes=180000,
        max_reflections=1,max_review_calls=DEFAULT_REVIEW_MAX_CALLS,review_doc_root=None,
        max_workers=DEFAULT_EXPERIENCE_WORKERS):
    """Bounded parallel review; each child owns its mutable model conversation.

    Custom factories may be called from different worker threads. Factory
    creation/progress callbacks are serialized, but client.invoke runs outside
    the state lock. The provided production factory creates a client per call.
    """
    if type(max_workers) is not int or not 1<=max_workers<=MAX_EXPERIENCE_WORKERS:
        raise ValueError(f'max_workers must be1..{MAX_EXPERIENCE_WORKERS}')
    if type(max_reflections) is not int or not 0<=max_reflections<=2:
        raise ValueError('max_reflections must be0..2')
    if type(max_review_calls) is not int or not MIN_REVIEW_MAX_CALLS<=max_review_calls<=12:
        raise ValueError('Invalid per-experience review call budget')
    validate_learning_model([task],spec)
    prepared=prepare_individual_experiences(task,source_attempt,max_input_bytes=max_input_bytes)
    folder=Path(folder);folder.mkdir(parents=True,exist_ok=False)
    source_copy=folder/'source_candidate';source_copy.mkdir()
    for name in ('request.json','response.json'):
        (source_copy/name).write_bytes((Path(source_attempt)/name).read_bytes())
    write_json(source_copy/'provenance.json',{k:v for k,v in prepared.items() if k!='children'})
    row.update(task_id=task['task_id'],review_unit='experience',status='running',
        original_experience_count=len(prepared['children']),experiences=[],calls=[],
        max_model_calls=len(prepared['children'])*(max_review_calls+max_reflections*(1+max_review_calls)),
        max_review_calls_per_candidate=max_review_calls,max_reflections_per_experience=max_reflections,
        initial_extraction_calls=0,source_response_sha256=prepared['source_response_sha256'],
        max_workers=max_workers,effective_workers=min(max_workers,len(prepared['children'])),
        execution_mode='bounded_parallel' if max_workers>1 else 'sequential')
    state_lock=RLock()
    accepted={}
    snapshots={}
    sequence=0
    snapshot_version=0
    work=[]

    def sync_locked():
        # Only immutable deep snapshots are published. Reading another worker's
        # live dict during json.dump could mix states or raise iteration errors.
        nonlocal snapshot_version
        snapshot_version+=1
        row['experiences']=[snapshots[index] for index in sorted(snapshots)]
        row['calls']=sorted((call for child in row['experiences'] for call in child['calls']),
                            key=lambda call:call['call_sequence'])
        row.update(snapshot_version=snapshot_version,model_calls=len(row['calls']),
            content_review_calls=sum(c['kind']=='content_review' for c in row['calls']),
            reflection_calls=sum(c['kind']=='validation_reflection' for c in row['calls']),
            reported_tokens=sum(c.get('total_tokens') or 0 for c in row['calls']),
            usage_missing_calls=sum(c.get('total_tokens') is None for c in row['calls']),
            accepted_experiences=len(accepted),routes=len(accepted))
        _atomic_write_json(folder/'individual_review.json',row)
        _atomic_write_json(folder/'accepted_index.json',{'review_unit':'experience','task_id':task['task_id'],
            'snapshot_version':snapshot_version,'original_experience_count':row['original_experience_count'],
            'accepted':[accepted[index] for index in sorted(accepted)],
            'scope':'Independently model-approved development candidates; no whole-set coverage or retrieval evaluation.'})

    # All split sources and private work directories are prepared before the
    # first paid call; queued children are visible in the initial snapshot.
    for item in prepared['children']:
        index=item['experience_index'];child_folder=folder/f'experience{index+1:02}'
        seed_folder=folder/'split_seeds'/f'experience{index+1:02}';seed_folder.mkdir(parents=True)
        write_json(seed_folder/'request.json',{'input':item['context'],'split_provenance':item['scope']})
        write_json(seed_folder/'response.json',{'content':json.dumps(item['annotation'],ensure_ascii=False),
            'finish_reason':'stop','usage':{},'origin':'deterministic_split_of_saved_candidate',
            'source_response_sha256':prepared['source_response_sha256'],'experience_scope':item['scope']})
        child={'task_id':task['task_id'],'experience_index':index,'status':'queued','routes':0,'calls':[]}
        snapshots[index]=deepcopy(child)
        work.append((item,child,child_folder,seed_folder))
    with state_lock:
        sync_locked()

    def run_one(item,child,child_folder,seed_folder):
        index=item['experience_index']

        def publish():
            with state_lock:
                snapshots[index]=deepcopy(child)
                sync_locked()

        def scoped_factory(chosen_factory):
            def invoke(spec,settings):
                nonlocal sequence
                with state_lock:
                    if sequence>=row['max_model_calls']:
                        blocked=child['calls'].pop()
                        child.setdefault('requests_not_sent',[]).append({'kind':blocked['kind'],'round':blocked['round']})
                        raise ValueError('Per-task model-call budget exhausted')
                    sequence+=1
                    child['calls'][-1].update(experience_index=index,call_sequence=sequence)
                    snapshots[index]=deepcopy(child)
                    sync_locked()
                    # Call creation/progress observers see the exact request
                    # that triggered them. Actual model I/O is outside this lock.
                    return chosen_factory(spec,{**settings,'task_id':task['task_id'],
                        'experience_index':index,'call_sequence':sequence})
            return invoke

        try:
            child['status']='running';publish()
            result=distill_task(task,child_folder,spec=spec,row=child,
                client_factory=scoped_factory(client_factory),
                review_client_factory=scoped_factory(review_client_factory or client_factory),
                max_tokens=max_tokens,max_input_bytes=max_input_bytes,max_reflections=max_reflections,
                max_review_calls=max_review_calls,review_doc_root=review_doc_root,
                experience_scope=item['scope'],prior_attempt=seed_folder,
                source_label=f"Independent experience review; source candidate {prepared['source_candidate_sha256']}; original route {index}")
            entry={'experience_index':index,'path_id':result['paths'][0]['path_id'],
                'import_records_file':str(child_folder/'import_records.json'),
                'import_records_sha256':file_hash(child_folder/'import_records.json')}
            with state_lock:
                accepted[index]=entry
        except Exception as exc:
            child['error_type']=type(exc).__name__
            if child['status']=='running':child['status']='failed'
        finally:
            publish()

    with ThreadPoolExecutor(max_workers=row['effective_workers'],thread_name_prefix='m4-experience') as executor:
        futures=[executor.submit(run_one,*arguments) for arguments in work]
        for future in as_completed(futures):
            future.result()
    with state_lock:
        row['status']=('all_experiences_accepted' if len(accepted)==len(prepared['children']) else
                       'partially_accepted' if accepted else 'no_experiences_accepted')
        sync_locked()
    return row


def main():
    """Preview by default; --call-api explicitly enables real review calls."""
    import argparse
    import evaluation_core as eval_test
    from .training_sources import DEFAULT_TRAINING_SET,load_training_set
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--training-set',type=Path,default=DEFAULT_TRAINING_SET)
    parser.add_argument('--task-id',type=int,required=True)
    parser.add_argument('--source-attempt',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--max-workers',type=int,choices=range(1,MAX_EXPERIENCE_WORKERS+1),default=DEFAULT_EXPERIENCE_WORKERS)
    parser.add_argument('--max-review-calls',type=int,choices=range(MIN_REVIEW_MAX_CALLS,13),default=DEFAULT_REVIEW_MAX_CALLS)
    parser.add_argument('--max-reflections',type=int,choices=(0,1,2),default=1)
    parser.add_argument('--max-tokens',type=int,default=DEFAULT_LEARNING_MAX_TOKENS)
    parser.add_argument('--max-input-bytes',type=int,default=180000)
    parser.add_argument('--call-api',action='store_true')
    args=parser.parse_args()
    if args.max_tokens<1 or args.max_input_bytes<1:
        parser.error('Token and input-byte limits must be positive')
    _,sources=load_training_set(args.training_set)
    task=next((task for task in sources if task['task_id']==args.task_id),None)
    if task is None:
        parser.error('Task is not in the current training set')
    spec=eval_test.load_agent('m4').SPEC
    validate_learning_model([task],spec)
    if not args.call_api:
        prepared=prepare_individual_experiences(task,args.source_attempt,max_input_bytes=args.max_input_bytes)
        count=len(prepared['children'])
        print(json.dumps({'status':'preview','task_id':args.task_id,'experience_count':count,
            'max_workers':args.max_workers,'effective_workers':min(args.max_workers,count),
            'max_model_calls':count*(args.max_review_calls+args.max_reflections*(1+args.max_review_calls)),
            'model_calls':0,'output':str(args.output),'output_created':False},ensure_ascii=False))
        return
    row=distill_task_by_experience(task,args.source_attempt,args.output,spec=spec,row={},
        max_workers=args.max_workers,max_review_calls=args.max_review_calls,max_reflections=args.max_reflections,
        max_tokens=args.max_tokens,max_input_bytes=args.max_input_bytes)
    print(json.dumps({key:row[key] for key in ('status','original_experience_count','accepted_experiences',
        'model_calls','reported_tokens','usage_missing_calls','max_workers','effective_workers')},ensure_ascii=False))


if __name__=='__main__':
    main()
