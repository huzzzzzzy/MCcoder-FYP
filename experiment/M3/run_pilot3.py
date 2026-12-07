"""Run exactly three M3 training tasks in one empty-start memory stream."""
from __future__ import annotations

import argparse
from dataclasses import asdict
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
from zoneinfo import ZoneInfo

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'eval_test.py').is_file())
sys.path.insert(0, str(ROOT))
from dotenv import load_dotenv

load_dotenv(ROOT / '.env', override=False)
import eval_test
from experiment.shared.userlib.llm_connection import model_name, output_label, resolve_connection, use_config
from experiment.shared.userlib.mceval_metrics import evaluate_task_log
from experiment.shared.userlib.wmx3_local_vm import probe_vm_connection
from experiment.M3.implementation.mccoder.src.m3_experiment import METHOD_VERSION

TASKS = [1, 9, 101]
ROUTES = {'official': 'deepseek_official.json', 'proxy': 'deepseek_proxy_compatible.json'}


def stamp():
    return datetime.now(ZoneInfo('Asia/Shanghai')).isoformat()


def write(path, data):
    path = Path(path)
    temporary = path.with_suffix(path.suffix + '.tmp')
    temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    os.replace(temporary, path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--route', choices=tuple(ROUTES), required=True)
    parser.add_argument('--model-name', default=None, help='Default: selected route default_model')
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--call-api', action='store_true')
    args = parser.parse_args()
    dataset = ROOT / 'datasets/unified_tasks'
    split_path = dataset / 'split_manifest.json'
    split = json.loads(split_path.read_text())
    assert set(TASKS) <= set(split['train_task_ids'])
    assert not os.getenv('M3_INITIAL_MEMORY'), 'Pilot must start with no initial memory'
    os.environ.update(M3_MEMORY_MODE='online', M3_MATTS_MODE='none', M3_MATTS_K='1')
    model_config = ROOT / 'experiment/shared/model_routes' / ROUTES[args.route]
    config_sha = hashlib.sha256(model_config.read_bytes()).hexdigest()
    with use_config(model_config):
        model = model_name(args.model_name, 'deepseek')
        connection = resolve_connection('deepseek', model)
    tasks = []
    for task_id in TASKS:
        path = dataset / f'{task_id}_Task.json'
        task = json.loads(path.read_text())
        tasks.append({'task_id': task_id, 'instruction': task['Instruction'],
                      'task_sha256': hashlib.sha256(path.read_bytes()).hexdigest()})
    plan = {'created_at': stamp(), 'method': 'M3', 'protocol': 'empty_start_sequential_pilot3',
            'method_version': METHOD_VERSION,
            'task_order': TASKS, 'tasks': tasks, 'model': model, 'route': args.route,
            'model_config': str(model_config), 'model_config_sha256': config_sha,
            'connection': connection.public_record(), 'initial_memory': 'empty',
            'memory_mode': 'online', 'matts_mode': 'none', 'workers': 1,
            'max_steps_per_task': 24, 'max_vm_submissions_per_task': 3,
            'human_guidance': False, 'dataset': str(dataset),
            'split_sha256': hashlib.sha256(split_path.read_bytes()).hexdigest(),
            'runner_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'output': str(args.output.absolute())}
    if not args.call_api:
        print(json.dumps({'status': 'preview', 'plan': plan}, ensure_ascii=False, indent=2))
        return 0
    # Check the device before spending any generation/learning tokens.
    endpoint = probe_vm_connection(timeout=3)
    output = args.output.absolute()
    output.mkdir(parents=True, exist_ok=False)
    shutil.copyfile(__file__, output / 'run_pilot.py')
    shutil.copyfile(model_config, output / 'model_route_snapshot.json')
    write(output / 'pilot_plan.json', plan)
    journal = {'status': 'running', 'started_at': stamp(), 'task_order': TASKS,
               'vm_endpoint': list(endpoint), 'completed_tasks': [], 'active_task': None}
    write(output / 'pilot_summary.json', journal)
    previous = []
    try:
        for task_id in TASKS:
            assert hashlib.sha256(model_config.read_bytes()).hexdigest() == config_sha, 'Route changed mid-stream'
            journal['active_task'] = task_id
            write(output / 'pilot_summary.json', journal)
            print(json.dumps({'event': 'pilot_task_start', 'task_id': task_id,
                              'previous_tasks': previous, 'time': stamp()}), flush=True)
            eval_test.run(agent_names=['m3'], model_names=[model], start_id=task_id,
                          end_id=task_id, dataset_path=str(dataset), sample_size=0,
                          workers=1, llm_provider='deepseek', max_steps=24,
                          task_split_manifest=str(split_path), task_split='train',
                          output_dir=str(output), model_config=str(model_config))
            folder = output / 'M3' / f'{output_label(model, "deepseek")}-M3' / f'task{task_id}'
            report = json.loads((folder / 'execution_report.json').read_text())
            bank = folder / 'reasoningbank'
            before = json.loads((bank / 'memory_before.json').read_text())
            after = json.loads((bank / 'memory_after.json').read_text())
            retrieval = json.loads((bank / 'retrieval.json').read_text())
            update = json.loads((bank / 'update.json').read_text())
            semantic = report.get('semantic_validation', {})
            infrastructure = update['status'] == 'infrastructure_error'
            strict = None
            if not infrastructure:
                strict = asdict(evaluate_task_log(task_id, folder / 'wmx3_task_log.txt', canonical_dir=dataset))
                write(folder / 'pilot_strict_verdict.json', strict)
            row = {'task_id': task_id, 'task_dir': str(folder),
                   'memory_before_tasks': before['task_count'],
                   'memory_after_tasks': after['task_count'],
                   'memory_before_items': before['memory_item_count'],
                   'memory_after_items': after['memory_item_count'],
                   'selected_prior_tasks': retrieval['selected_task_ids'],
                   'memory_injected': retrieval['injected'],
                   'before_sha256': before['sha256'], 'after_sha256': after['sha256'],
                   'learning_status': update['status'],
                   'execution_ok': report.get('ok'), 'execution_error_kind': report.get('error_kind'),
                   'infrastructure_error': infrastructure,
                   'learning_reported_tokens': update.get('learning_reported_tokens'),
                   'semantic_verdict': semantic.get('verdict'),
                   'semantic_review_completed': semantic.get('model_verdict_submitted', False),
                   'strict_verdict': strict,
                   'generation_metrics': report.get('session_metrics', {}),
                   'device_submissions': report.get('attempt_count', len(report.get('wmx3_attempts', []))),
                   'reported_tokens_including_review': report.get('semantic_review', {}).get(
                       'generation_learning_and_review_reported_tokens')}
            journal['completed_tasks'].append(row)
            write(output / 'pilot_summary.json', journal)
            assert not infrastructure, 'Provider/runtime failure; stop without learning or advancing'
            observed_before = [r['task_id'] for r in before['observations']]
            assert observed_before == previous, 'Previous-task lineage mismatch'
            assert before['task_count'] == len(previous), 'Missing prior published memory'
            assert update['status'] == 'updated', 'Memory publication failed; stop before next task'
            assert after['task_count'] == len(previous) + 1
            assert semantic.get('model_verdict_submitted') is True, 'Independent review incomplete; stop'
            if previous:
                assert retrieval['injected'] and set(retrieval['selected_task_ids']) <= set(previous)
            else:
                assert not retrieval['injected'] and retrieval['selected_task_ids'] == []
            previous.append(task_id)
            print(json.dumps({'event': 'pilot_task_complete', **{k: row[k] for k in (
                'task_id', 'memory_before_items', 'memory_after_items', 'selected_prior_tasks',
                'learning_status', 'semantic_verdict', 'device_submissions')}}, ensure_ascii=False), flush=True)
        journal.update(status='complete', active_task=None, finished_at=stamp())
    except BaseException as exc:
        journal.update(status='interrupted', stopped_at=stamp(), error_type=type(exc).__name__)
        secrets = [v for k, v in os.environ.items() if any(s in k.upper() for s in ('KEY', 'TOKEN', 'SECRET')) and v]
        message = str(exc)
        for secret in secrets:
            message = message.replace(secret, '<redacted>')
        journal['error'] = message[:2000]
        write(output / 'pilot_summary.json', journal)
        print(json.dumps({'event': 'pilot_stopped', 'summary': str(output / 'pilot_summary.json'),
                          'error_type': type(exc).__name__, 'error': journal['error']}, ensure_ascii=False), flush=True)
        return 1
    finally:
        write(output / 'pilot_summary.json', journal)
    print(json.dumps({'event': 'pilot_complete', 'summary': str(output / 'pilot_summary.json')}, ensure_ascii=False), flush=True)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
