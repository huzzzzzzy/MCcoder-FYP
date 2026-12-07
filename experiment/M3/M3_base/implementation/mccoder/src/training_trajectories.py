"""Freeze M2 training evidence once for both M4 and M6; never read answers.

Run this module with --help. This command performs no model or device calls.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import tempfile

from .m2_experiment import _replay_program_mutations


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False)


def digest(value):
    return hashlib.sha256(canonical(value).encode()).hexdigest()


def file_hash(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_json(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')


def safe_file(root, relative):
    root = Path(root).absolute()
    relative = Path(relative)
    if relative.is_absolute() or '..' in relative.parts:
        raise ValueError('unsafe evidence path')
    path = root / relative
    if root.is_symlink() or any((root / Path(*relative.parts[:i])).is_symlink()
                                 for i in range(1, len(relative.parts)+1)):
        raise ValueError('symlink in evidence path')
    if not path.is_file():
        raise ValueError(f'missing evidence file: {relative}')
    return path


def read_records(path):
    records = [json.loads(line) for line in Path(path).read_text(encoding='utf-8').splitlines() if line.strip()]
    if not records or any(not isinstance(row, dict) for row in records):
        raise ValueError('invalid or empty event records')
    return records


def load_training_partition(path):
    path = Path(path).absolute()
    payload = json.loads(safe_file(path.parent, path.name).read_text(encoding='utf-8'))
    if payload.get('partition') != 'train':
        raise ValueError('only a train partition is allowed')
    tasks = payload.get('tasks', [])
    ids = payload.get('task_ids', [])
    if (not ids or any(type(i) is not int or i < 1 for i in ids)
            or len(set(ids)) != len(ids) or {t['task_id'] for t in tasks} != set(ids)):
        raise ValueError('invalid training task catalog')
    return path, payload, {row['task_id']: row for row in tasks}


def read_task(task_dir, partition_dir, task_entry):
    """Cross-check identity, version, successful mutations and every submission."""
    task_id = task_entry['task_id']
    task_dir = Path(task_dir).absolute()
    name = f'{task_id}_Task.json'
    declared = [f for f in task_entry['files'] if f['filename'] == name]
    if len(declared) != 1:
        raise ValueError('task JSON absent from split catalog')
    task_path = safe_file(partition_dir, name)
    if file_hash(task_path) != declared[0]['sha256']:
        raise ValueError('training task JSON hash mismatch')
    task = json.loads(task_path.read_text(encoding='utf-8'))
    instruction = task['Instruction']
    if task['TaskId'] != task_id or not isinstance(instruction, str) or not instruction.strip():
        raise ValueError('training task identity mismatch')
    files = {}

    def read(relative):
        path = safe_file(task_dir, relative)
        raw = path.read_bytes()
        files[str(relative)] = hashlib.sha256(raw).hexdigest()
        return raw.decode('utf-8')

    host = [json.loads(line) for line in read('execution_events.jsonl').splitlines() if line.strip()]
    starts = [r['data'] for r in host if r.get('type') == 'task/start']
    ends = [r['data'] for r in host if r.get('type') == 'task/end']
    if len(starts) != 1 or not ends:
        raise ValueError('requires one task/start and terminal task/end')
    start = starts[0]
    if start['task_id'] != task_id or start['instruction_sha256'] != hashlib.sha256(instruction.encode()).hexdigest():
        raise ValueError('M2 trajectory instruction differs from the training task')
    limits = start.get('generation_limits')
    if (start.get('agent_name') != 'm2' or not isinstance(limits, dict)
            or type(limits.get('max_tool_steps_per_turn')) is not int
            or 'max_correction_attempts' not in limits
            or (limits['max_correction_attempts'] is not None
                and (type(limits['max_correction_attempts']) is not int or limits['max_correction_attempts'] < 0))):
        raise ValueError('requires M2 identity and recorded actual generation limits; older runs need a separate provenance audit')
    fingerprint = start.get('runtime_fingerprint', {})
    if not fingerprint.get('m2_runtime_entry'):
        raise ValueError('trajectory is not identified as the M2 runtime')
    if any(r.get('type') == 'retrieval-history/prompt-injection' and r['data'].get('injected') for r in host):
        raise ValueError('M2 source must not contain cross-task experience')
    template = read('ProgramTemplate.cpp')
    if hashlib.sha256(template.encode()).hexdigest() != start['template_sha256']:
        raise ValueError('source template hash mismatch')
    program = read('Program.cpp')
    sessions = []
    for path in sorted((task_dir/'harness_sessions').rglob('session.jsonl')):
        records = [json.loads(line) for line in read(path.relative_to(task_dir)).splitlines() if line.strip()]
        headers = [r for r in records if r.get('type') == 'session']
        if len(headers) != 1 or not headers[0].get('id', '').startswith(f'm2-task{task_id}-'):
            raise ValueError('session identity is not the matching M2 task')
        sessions.append({'source_run': headers[0]['id'], 'records': records})
    # One persisted Session includes continuation turns in original order.
    if len(sessions) != 1:
        raise ValueError('requires exactly one complete persisted M2 Session')
    versions = {hashlib.sha256(template.encode()).hexdigest(): template}
    final_hash, _ = _replay_program_mutations(sessions[0]['records'], template,
                                             on_mutation=lambda sha, code: versions.__setitem__(sha, code))
    if final_hash != hashlib.sha256(program.encode()).hexdigest():
        raise ValueError('final Program.cpp does not match successful Session mutations')
    attempt_starts = {}
    attempts = []
    for row in host:
        data = row.get('data', {})
        if row.get('type') == 'wmx3/attempt-start':
            if data['attempt_id'] in attempt_starts:
                raise ValueError('duplicate submission attempt')
            attempt_starts[data['attempt_id']] = data
        elif row.get('type') == 'wmx3/result':
            begun = attempt_starts.pop(data['attempt_id'], None)
            if (begun is None or begun['code_sha256'] != data['code_sha256']
                    or begun['candidate_index'] != data['candidate_index']
                    or data['candidate_index'] != len(attempts)):
                raise ValueError('submission/result evidence is inconsistent')
            code = versions.get(data['code_sha256'])
            if code is None:
                raise ValueError('submitted source cannot be reconstructed from the Session')
            attempts.append({**data, 'code': code})
    if attempt_starts:
        raise ValueError('incomplete submission evidence')
    status = ends[-1].get('status')
    if status not in {'success', 'failed'}:
        raise ValueError('unknown terminal task status')
    terminal = read('result_final_success.txt' if status == 'success' else 'result_final_failed.txt')
    if status == 'success' and (not attempts or not attempts[-1].get('ok')):
        raise ValueError('success marker has no successful execution evidence')
    # Actual returned logs only; never open execution_report/strict/reference files.
    logs = {path.name: read(path.name) for path in sorted(task_dir.glob('wmx3_task_log*.txt'))}
    conditions = {key: start.get(key) for key in ('provider', 'model', 'runtime_model', 'template_sha256')}
    conditions['runtime_fingerprint'] = fingerprint
    conditions['generation_limits'] = limits
    return {'schema_version': 1, 'task_id': task_id, 'instruction': instruction,
            'source_agent': 'm2', 'source_files': files, 'conditions': conditions,
            'host_events': host, 'sessions': sessions, 'attempts': attempts,
            'final_code': program, 'template': template, 'terminal_status': status,
            'terminal_response': terminal, 'returned_logs': logs,
            'truth_boundary': 'M2 tool/build/run evidence only; no reference program, strict verdict, or semantic/physical correctness certificate.'}


def export_bundle(source_root, train_manifest, output, *, allow_partial=False):
    manifest_path, partition, tasks = load_training_partition(train_manifest)
    source_root, output = Path(source_root).absolute(), Path(output).absolute()
    if source_root.is_symlink() or not source_root.is_dir() or output.exists():
        raise ValueError('source must be a regular directory and output must be new')
    dirs = {}
    for path in source_root.iterdir():
        match = re.fullmatch(r'task([1-9][0-9]*)', path.name)
        if match:
            number = int(match[1])
            if number not in tasks:
                raise ValueError(f'task {number} is outside the training partition')
            dirs[number] = path
    if not dirs or (not allow_partial and set(dirs) != set(tasks)):
        raise ValueError('incomplete training runs; use --allow-partial only for development')
    output.parent.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix='.m2-training-', dir=output.parent))
    try:
        entries = []
        condition_hash = None
        for task_id in sorted(dirs):
            task = read_task(dirs[task_id], manifest_path.parent, tasks[task_id])
            current = digest(task['conditions'])
            if condition_hash is not None and current != condition_hash:
                raise ValueError('mixed M2 model/template/runtime conditions; collect one frozen training batch')
            condition_hash = current
            file = f'task{task_id}.json'
            write_json(staging/file, task)
            entries.append({'task_id': task_id, 'path': file, 'sha256': file_hash(staging/file)})
        manifest = {'schema_version': 1, 'kind': 'm2_training_trajectories', 'source_agent': 'm2',
                    'partition': 'train', 'split_name': partition.get('split_name'),
                    'train_manifest_sha256': file_hash(manifest_path),
                    'complete_train': set(dirs) == set(tasks), 'conditions_sha256': condition_hash,
                    'task_order': sorted(dirs), 'source_root': str(source_root), 'tasks': entries}
        manifest['bundle_sha256'] = digest(manifest)
        write_json(staging/'manifest.json', manifest)
        staging.rename(output)
        return manifest
    finally:
        if staging.exists():
            shutil.rmtree(staging)


def load_bundle(root):
    root = Path(root).absolute()
    manifest = json.loads(safe_file(root, 'manifest.json').read_text(encoding='utf-8'))
    identity = dict(manifest)
    expected = identity.pop('bundle_sha256')
    if (digest(identity) != expected or manifest.get('kind') != 'm2_training_trajectories'
            or manifest.get('partition') != 'train' or manifest.get('source_agent') != 'm2'):
        raise ValueError('invalid training bundle identity')
    tasks = []
    for item in manifest['tasks']:
        path = safe_file(root, item['path'])
        if file_hash(path) != item['sha256']:
            raise ValueError('training bundle evidence hash mismatch')
        task = json.loads(path.read_text(encoding='utf-8'))
        if (task['task_id'] != item['task_id'] or task['source_agent'] != 'm2'
                or digest(task['conditions']) != manifest['conditions_sha256']):
            raise ValueError('training task/conditions differ from bundle')
        tasks.append(task)
    if [t['task_id'] for t in tasks] != manifest['task_order'] or len(set(manifest['task_order'])) != len(tasks):
        raise ValueError('training task order mismatch')
    return manifest, tasks


def validate_learning_model(tasks, spec):
    if any(task['conditions']['provider'] != spec.model_provider
           or task['conditions']['runtime_model'] != spec.model_name for task in tasks):
        raise ValueError('learning provider/model must match the frozen M2 source')


def excerpt(value, limit):
    raw = value if isinstance(value, str) else canonical(value)
    shown = raw if len(raw) <= limit else raw[:limit//2]+'\n[... omitted ...]\n'+raw[-limit//2:]
    return {'text': shown, 'truncated': len(raw) > limit, 'original_chars': len(raw),
            'sha256': hashlib.sha256(raw.encode()).hexdigest()}


def learning_view(task):
    """Bound the model input while retaining the full original task in the bundle."""
    attempts = []
    for attempt in task['attempts']:
        attempts.append({**{k: attempt.get(k) for k in
                            ('attempt_id','candidate_index','code_sha256','ok','error_kind')},
                         'code': excerpt(attempt['code'], 14000),
                         'execution': excerpt(attempt.get('wmx3_run'), 8000),
                         'diagnostics': excerpt(attempt.get('codereturn', ''), 10000)})
    trace = [r for session in task['sessions'] for r in session['records']
             if r.get('type') in {'assistant/message','tool/result'}]
    return {'task_id':task['task_id'], 'instruction':excerpt(task['instruction'],6000),
            'source_task_sha256':digest(task), 'source_files':task['source_files'],
            'attempts':attempts, 'final_code':excerpt(task['final_code'],14000),
            'terminal_status':task['terminal_status'],
            'terminal_response':excerpt(task['terminal_response'],6000),
            'trace_tail':[excerpt(r,1800) for r in trace[-12:]],
            'trace_events_total':len(trace), 'trace_truncated':len(trace)>12,
            'truth_boundary':task['truth_boundary'],
            'input_boundary':'Model excerpts may be truncated; hashes refer to full evidence in the frozen bundle. Do not infer omitted facts.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-root', type=Path, required=True)
    parser.add_argument('--train-manifest', type=Path, default=Path('archive/datasets/source_snapshots_20261023/train/split_manifest.json'))
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--allow-partial', action='store_true')
    args = parser.parse_args()
    result = export_bundle(args.source_root, args.train_manifest, args.output, allow_partial=args.allow_partial)
    print(json.dumps({'bundle_sha256': result['bundle_sha256'], 'tasks': len(result['tasks']),
                      'complete_train': result['complete_train']}, ensure_ascii=False))


if __name__ == '__main__':
    main()
