"""Bind the15 authored prompts to current failed evidence; no external calls."""
from collections import Counter
from pathlib import Path
import hashlib
import json
import re

OUT=Path(__file__).resolve().parent
ROOT=next(p for p in OUT.parents if (p/'eval_test.py').is_file())
IDS=[19,38,40,44,49,75,77,78,89,111,141,143,200,203,204]
API=ROOT/'docs/wmx3/wmx3_kb/grep_docs/api/wmx3Api'


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def rel(path):
    return str(Path(path).relative_to(ROOT))


def write(path,value):
    Path(path).write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


REVIEW={
19:('五次IO脉冲','修IoModule类型别名，保留Output1.1的五次200ms高脉冲',3,
    ['using IoModule','PulseHighTime','CycleCount'],['Io/SetOutBit.md','Io/_overview.md']),
38:('IO条件事件','统一IO事件类型，保留ID5与Axis8相对+130及真实触发等待',4,
    ['Io io','IoEventInput','RelativeTargetDistance'],['IoEventInput/_overview.md','EventControl/SetEvent.md','CoreMotionEventOutput/OutputFunctionArguments/StartSingleMov.md','EventOption/_overview.md']),
40:('剩余时间触发定位','修不可用TriggerPosCommand，保留100ms触发和-66.6→+66.6',4,
    ['Motion::TriggerPosCommand','TriggerType::RemainingTime','trigPosCommand.target'],['Motion/StartPos.md','Trigger/_overview.md','TriggerType/_overview.md']),
44:('插补触发另一轴','修Axis8命令绑定，保留双轴插补及触发动作完成判断',4,
    ['WaitForTriggeredAxisAtTarget','Motion::TriggerPosCommand','triggeredPos.trigger.triggerValue'],['Motion/StartLinearIntplPos.md','Motion/StartPos.md','Trigger/_overview.md']),
49:('触发速度序列','删除探针和#if0，恢复Axis9到180及60/90/60/30变速',6,
    ['ProbeValueShower','StartPos(nullptr)','#if 0','overrideVelocities'],['Motion/OverrideVel.md','Motion/StartPos.md','TriggerType/_overview.md','Motion/Wait.md']),
75:('Normal E-CAM','撤掉未提交探针和禁用段，保留七点表及master -100→300',8,
    ['ProbeEcamParameterType','#if 0','AdvSync::ECAMData','StartEcamFromMasterCommandPosition'],['AdvSync/StartECAM.md','AdvSync/ECAMData.md','AdvSync/ECAMType.md','AdvSync/StopECAM.md']),
77:('Periodic E-CAM','删除WrongType探针，保留三点表、正向单圈和原配置恢复',8,
    ['struct WrongType','AdvSync::ECAMData','SingleTurnEncoderCount'],['AdvSync/StartECAM.md','AdvSync/ECAMType.md','Config/SetSingleTurn.md']),
78:('Repeat E-CAM','从783字节探针恢复完整模板及第一次候选，再适配E-CAM',8,
    ['namespace probe','StartEcamProbe','int main()'],['AdvSync/StartECAM.md','AdvSync/ECAMData.md','AdvSync/ECAMType.md']),
89:('LessThan PSO','完成callPso改名，保留1557有界重试及三个比较点',3,
    ['CallPsoWithRetry','callPso(','PsoSettingsPending'],['EventControl/SetPSOConfig.md','EventControl/SetPSOMultipleData.md','EventControl/StartPSO.md','EventControl/StopPSO.md']),
111:('六段复合运动','先验证已修枚举，保留六任务并核对缓冲完成和1.5s样条',2,
    ['CyclicBufferCommandType::T type','RunCyclicBufferMotion','SplineProfileVelocity','RunSplineMotion'],['CyclicBufferCommandType/_overview.md','CyclicBuffer/CloseCyclicBuffer.md','AdvMotion/StartCSplinePos.md']),
141:('触发定位加条件事件','修后段-500触发绑定，保留+100事件且如实报告可达性',5,
    ['Motion::TriggerPosCommand','EventTriggerPosition','TriggerMoveTarget'],['Motion/StartPos.md','Trigger/_overview.md','CoreMotionEventInput/InputFunctionArguments/EqualPos.md','EventControl/SetEvent.md']),
143:('触发定位加条件事件','保留后段-300及guard，修绑定并报告+100条件事件状态',5,
    ['Motion::TriggerPosCommand','Axis10TriggeredTarget','ConfigureEventBeforeAxis10Move','EventRemovalGuard'],['Motion/StartPos.md','Trigger/_overview.md','CoreMotionEventInput/InputFunctionArguments/EqualPos.md','EventControl/RemoveEvent.md']),
200:('低电平触发相对运动','修IO签名，保留Output1.0/ID2/Axis9+140及显式删除',4,
    ['WriteRecordedOutput','IoEventInput','WaitForEventMotionCompletion'],['Io/SetOutBit.md','IoEventInput/_overview.md','EventOption/_overview.md','EventControl/RemoveEvent.md']),
203:('低电平触发相对运动','修类型并将自动删事件等待改为真实动作确认和显式删除',5,
    ['WriteTaskOutput','eventOption.singleShot','while (TaskEventExists'],['Io/SetOutBit.md','IoEventInput/_overview.md','EventOption/_overview.md','EventControl/GetEventOption.md']),
204:('低电平触发相对运动','修IO类型，删除StartSingleMov上错误singleShot成员',4,
    ['relativeMove.singleShot','relativeMove.disableAfterActivate','ReadTaskOutputBit'],['Io/SetOutBit.md','IoEventInput/_overview.md','EventOption/_overview.md','CoreMotionEventOutput/OutputFunctionArguments/StartSingleMov.md']),
}


def main():
    assert not (OUT/'guidance_manifest.json').exists(),'Do not replace a published prompt package'
    current=ROOT/'archive/datasets/training_trajectories_auxiliary_20261101/source_management'
    index=read(current/'training_records.json')
    rows={r['task_id']:r for r in index['records']}
    v=read(current/'verification.json')
    protected={**v['protected_files'],**v['raw_evidence_hashes']}
    for name in ('manifest.json','training_records.json','current.json','verification.json','evaluation_summary.json'):
        protected[rel(current/name)]=sha(current/name)
    records=[]
    api_hashes={}
    files=list((OUT/'tasks').glob('task*_resume_zh.txt'))
    assert len(files)==15 and {int(re.search(r'task(\d+)',p.name)[1]) for p in files}==set(IDS)
    for n in IDS:
        row=rows[n]
        task=read(ROOT/row['trajectory_file'])
        folder=ROOT/row['source_directory']
        question=ROOT/row['task_file']
        assert sha(question)==row['task_file_sha256']
        assert task['instruction']==read(question)['Instruction']
        assert row['execution_status']=='submitted_failure' and not row['has_engineer_guidance']
        assert (folder/'Program.cpp').read_text()==task['final_code']
        attempts=task['attempts']
        last=attempts[-1]
        assert last['error_kind']=='wmx3_build' and not last['ok']
        session,=(folder/'harness_sessions').rglob('session.jsonl')
        header=json.loads(session.read_text().splitlines()[0])
        host=[json.loads(line) for line in (folder/'execution_events.jsonl').read_text().splitlines() if line.strip()]
        start=next(e['data'] for e in host if e['type']=='task/start')
        for p in (folder/'Program.cpp',folder/'ProgramTemplate.cpp',folder/'execution_events.jsonl',folder/'execution_report.json',session,ROOT/row['trajectory_file'],question):
            protected[rel(p)]=sha(p)
        topic,focus,target,needles,docs=REVIEW[n]
        prompt=OUT/f'tasks/task{n}_resume_zh.txt'
        text=prompt.read_text()
        assert f'第{n}题' in text and '提交' in text
        anchors={}
        for needle in needles:
            hits=[i for i,line in enumerate(task['final_code'].splitlines(),1) if needle in line]
            assert hits,(n,needle)
            anchors[needle]=hits
        doc_refs=[]
        for doc in docs:
            p=API/doc
            assert p.is_file(),p
            api_hashes[rel(p)]=sha(p)
            doc_refs.append('wmx3_kb/grep_docs/api/wmx3Api/'+doc)
        text+='\n定向资料入口（按需查具体字段，不重复通读）：\n'+'\n'.join('- '+ref for ref in doc_refs)+'\n'
        prompt.write_text(text)
        build=(last['wmx3_run'].get('build') or {})
        errors=[]
        seen=set()
        for line in (build.get('stdout','')+'\n'+build.get('stderr','')).splitlines():
            match=re.search(r'Program.cpp\((\d+)\): (?:fatal )?error ([A-Z]\d+): (.*)',line)
            if match and match[3] not in seen:
                errors.append({'last_submitted_line':int(match[1]),'code':match[2],'message':match[3]})
                seen.add(match[3])
        prior_calls=row['observed_main_model_calls']
        records.append({'task_id':n,'topic':topic,'focus':focus,
            'status':'prepared_not_run','guidance_file':rel(prompt),'guidance_sha256':sha(prompt),
            'source_directory':rel(folder),'source_task_id_in_index':row['source_task_id'],
            'recorded_runtime_task_id':start['task_id'],
            'current_task_file':rel(question),'current_task_sha256':sha(question),
            'instruction_sha256':row['instruction_sha256'],
            'source_trajectory':row['trajectory_file'],'source_trajectory_sha256':sha(ROOT/row['trajectory_file']),
            'source_program_sha256':sha(folder/'Program.cpp'),
            'source_template_sha256':sha(folder/'ProgramTemplate.cpp'),
            'source_events_sha256':sha(folder/'execution_events.jsonl'),
            'source_session_file':rel(session),'source_session_sha256':sha(session),'session_id':header['id'],
            'prior_steps':prior_calls,'prior_submissions':len(attempts),
            'prior_step_limit':row['original_generation_limits']['max_tool_steps_per_turn'],
            'prior_max_corrections':row['original_generation_limits']['max_correction_attempts'],
            'last_submitted_code_sha256':last['code_sha256'],
            'current_code_differs_from_last_submission':task['final_code']!=last['code'],
            'last_compile_errors':errors,'current_source_anchors':anchors,'api_sources':doc_refs,
            'proposed_continuation':{'additional_main_steps':24,'target_total_main_steps':prior_calls+24,
                'additional_submission_limit':3,'additional_standard_corrections':2,
                'first_submission_target_new_step':target,
                'preserve_original_session_in_isolated_copy':True,'budget_not_applied':True,
                'new_stage_submission_budget_required':True,
                'original_submission_budget_exhausted':len(attempts)>=3},
            'guidance_injected':False,'model_calls':0,'wmx3_submissions':0})
    assert [r['task_id'] for r in records if r['current_code_differs_from_last_submission']]==[75,89,111]
    assert [r['task_id'] for r in records if r['prior_submissions']>=3]==[49,77,78]
    manifest={'schema_version':1,'kind':'task_specific_engineer_guidance','guidance_version':'remaining15-compile-recovery-v1',
        'status':'prepared_not_run','task_ids':IDS,'task_count':15,
        'training_index':rel(current/'training_records.json'),'training_index_sha256':sha(current/'training_records.json'),
        'task_specific_prompts':records,
        'source_scope':'These15 current failed training trajectories, actual current instructions, full candidate source, original compile/run feedback, preserved Session endpoints and local API documentation. No model or VM program execution.',
        'target_reference_programs_used':False,'target_canonical_logs_used':False,
        'historical_success_candidates_used':False,'external_strict_or_semantic_verdict_in_prompt':False,
        'source_access_note':'A broad local search incidentally returned an unrelated task35 reference excerpt; it was not retained as guidance evidence or used to provide a replacement API signature.',
        'installed_sdk_header_read':False,
        'user_constraint':'Do not continue checking the Windows SDK; prepare the guidance using existing evidence.',
        'api_evidence':api_hashes,
        'static_uncertainties':{'trigger_binding_tasks':[40,44,49,141,143],
            'ecam_table_and_start_interface_tasks':[75,77,78],
            'note':'Concrete replacement signatures are not certified; the prompts explicitly retain the unresolved binding/configuration step and do not invent an SDK type.'},
        'protected_hashes':protected,'guidance_injected':False,'model_calls':0,
        'compilation_calls':0,'wmx3_submissions':0,'training_selection_changed':False}
    for p,h in protected.items():
        assert sha(ROOT/p)==h,p
    for p,h in api_hashes.items():
        assert sha(ROOT/p)==h,p
    write(OUT/'guidance_manifest.json',manifest)
    write(OUT/'engineer_reviews.json',{'kind':'static_per_task_engineer_review','task_count':15,
        'records':[{k:r[k] for k in ('task_id','topic','focus','current_source_anchors',
            'last_compile_errors','current_code_differs_from_last_submission','api_sources')} for r in records],
        'source_scope':manifest['source_scope'],'not_a_runtime_success_certificate':True})
    verification={'status':'passed','task_count':15,'unique_task_prompts':15,'current_instruction_matches':15,
        'source_program_and_session_bindings':15,'source_anchor_checks':sum(len(r['current_source_anchors']) for r in records),
        'api_files_checked':len(api_hashes),'protected_hashes_checked':len(protected),
        'post_submission_changes_identified':[75,89,111],'original_submission_budget_exhausted':[49,77,78],
        'prompt_sha256':{str(r['task_id']):r['guidance_sha256'] for r in records},
        'guidance_manifest_sha256':sha(OUT/'guidance_manifest.json'),
        'prepared_only':True,'guidance_injected':False,'new_model_calls':0,'new_compilations':0,
        'new_wmx3_submissions':0,'original_training_records_unchanged':True,'target_references_used':False}
    write(OUT/'verification.json',verification)
    print(json.dumps({k:v for k,v in verification.items() if k!='prompt_sha256'},ensure_ascii=False))


if __name__=='__main__':main()
