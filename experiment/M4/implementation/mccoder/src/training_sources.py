"""Read learning inputs with partition checks against the unified task split.

Evaluation files, historical branches and reusable translated guidance are never
opened. Files are bound to the package manifest; actual historical guidance and
per-source conditions remain attached to each task. Tasks are streamed so the
full 92-session corpus need not be held in memory.
"""
from __future__ import annotations

from collections import defaultdict
import hashlib
import json
from pathlib import Path

from experiment.M4.implementation.mccoder.base_m2.training_trajectories import digest
from experiment.shared.userlib.training_partition import load_training_partition

DEFAULT_TRAINING_SET = Path(__file__).resolve().parents[5] / 'datasets/training_trajectories'


class TrainingSources:
    def __init__(self, root):
        self.root = Path(root).expanduser().absolute()
        manifest_path = self._local('manifest.json')
        package = json.loads(manifest_path.read_text(encoding='utf-8'))
        identity = dict(package)
        expected = identity.pop('manifest_sha256', None)
        if (package.get('kind') != 'wmx3_self_contained_training_dataset'
                or package.get('schema_version') != 2
                or package.get('partition') != 'train' or digest(identity) != expected):
            raise ValueError('Expected the current self-contained training_set manifest')
        self.inventory = package['files']
        self.files = {'manifest.json'}
        split, partition = load_training_partition(package.get('task_split_manifest'))
        if (package.get('path_base') != 'package_root'
                or package.get('external_evaluation_verdicts_included') is not False
                or 'learning_index' in package or 'learning_index.json' in self.inventory):
            raise ValueError('Invalid training manifest or evaluation boundary')
        self.rows = package.get('records')
        if not isinstance(self.rows, list) or not all(isinstance(row, dict) for row in self.rows):
            raise ValueError('Training manifest must contain inline task records')
        ids = [row['task_id'] for row in self.rows]
        if (not ids or any(type(n) is not int or n < 1 for n in ids)
                or ids != sorted(set(ids)) or ids != package['task_ids']
                or len(ids) != package['task_count']
                or set(ids) != set(split['train_task_ids'])
                or set(ids) & set(split['test_task_ids'])):
            raise ValueError('Training index must cover exactly the declared training partition')
        groups = defaultdict(list)
        for row in self.rows:
            n = row['task_id']
            task = self._read(row['task_file'], f'tasks/task{n}/{n}_Task.json', row['task_file_sha256'])
            if task.get('TaskId') != n or not isinstance(task.get('Instruction'), str):
                raise ValueError('Training task identity mismatch')
            groups[' '.join(task['Instruction'].split())].append(n)
        self.duplicates = {n: members for members in groups.values() if len(members) > 1 for n in members}
        self.manifest = {
            'kind': 'curated_training_set_v1',
            'dataset_version': package['dataset_version'],
            'bundle_sha256': expected,
            'training_records_sha256': digest(self.rows),
            'task_split_manifest': partition['path'],
            'task_split_manifest_sha256': partition['sha256'],
            'task_order': ids, 'complete_train': True,
            'conditions_sha256': digest([row['conditions'] for row in self.rows]),
            'source_conditions_policy': 'per_task_actual_conditions',
        }

    def _local(self, name):
        path = Path(name)
        if path.is_absolute() or '..' in path.parts:
            raise ValueError('Unsafe training input path')
        target = self.root / path
        if not target.is_file() or any(p.is_symlink() for p in [target, *target.parents] if p.is_relative_to(self.root)):
            raise ValueError(f'Missing or symlinked training input: {name}')
        return target

    def _bytes(self, name, required, expected=None):
        if name != required:
            raise ValueError(f'Unexpected learning input path: {name}')
        content = self._local(name).read_bytes()
        actual = hashlib.sha256(content).hexdigest()
        if actual != self.inventory.get(name) or (expected is not None and actual != expected):
            raise ValueError(f'Training input hash mismatch: {name}')
        self.files.add(name)
        return content

    def _read(self, name, required, expected=None):
        return json.loads(self._bytes(name, required, expected))

    def __len__(self):
        return len(self.rows)

    def __iter__(self):
        sessions = set()
        for row in self.rows:
            n = row['task_id']; prefix = f'tasks/task{n}'
            task = self._read(row['task_file'], f'{prefix}/{n}_Task.json', row['task_file_sha256'])
            trajectory = self._read(row['trajectory_file'], f'{prefix}/trajectory.json', row['trajectory_sha256'])
            mapping = self._read(row['source_map'], f'{prefix}/source_map.json')
            program = self._bytes(row['final_code'], f'{prefix}/Program.cpp').decode('utf-8')
            attempts = trajectory.get('attempts', [])
            if (trajectory.get('task_id') != n or task.get('TaskId') != n
                    or trajectory.get('source_agent') != 'm2'
                    or trajectory.get('instruction') != task['Instruction']
                    or trajectory.get('conditions') != row['conditions']
                    or mapping.get('task_id') != n
                    or trajectory.get('final_code') != program
                    or not attempts or row.get('execution_success') is not True
                    or row.get('attempt_count') != len(attempts) or not attempts[-1].get('ok')
                    or attempts[-1].get('code') != program):
                raise ValueError(f'Training trajectory/code/conditions mismatch: task{n}')
            for attempt in attempts:
                if hashlib.sha256(attempt['code'].encode()).hexdigest() != attempt['code_sha256']:
                    raise ValueError(f'Submission code hash mismatch: task{n}')
            actual_sessions = trajectory.get('sessions', [])
            if len(actual_sessions) != 1 or not actual_sessions[0].get('records'):
                raise ValueError(f'Expected one complete primary Session: task{n}')
            session = actual_sessions[0]
            session_ids = {r.get('id') for r in session['records'] if r.get('type') == 'session'}
            if not session.get('source_run') or session_ids != {session['source_run']} or session['source_run'] in sessions:
                raise ValueError(f'Duplicate or mismatched primary Session: task{n}')
            sessions.add(session['source_run'])
            raw = {f['original_relative_path']: f['sha256'] for f in mapping['raw_files']}
            if raw != trajectory['source_files']:
                raise ValueError(f'Source map differs from trajectory: task{n}')
            guidance = []
            for item in mapping['actual_guidance']:
                name = item['path']
                if not name.startswith(prefix + '/guidance/actual_') or not name.endswith('.txt'):
                    raise ValueError('Only actual per-task engineer guidance is a learning input')
                text = self._bytes(name, name, item['sha256']).decode('utf-8')
                guidance.append({**{k: item.get(k) for k in ('path', 'sha256', 'language_observed', 'guidance_version')},
                                 **{k: item[k] for k in ('normalized_for_training', 'original_sha256', 'normalization_rule') if k in item},
                                 'text': text})
            if bool(guidance) != row['has_engineer_guidance']:
                raise ValueError(f'Engineer guidance flag/evidence mismatch: task{n}')
            trajectory['training_source'] = {
                **{key: row.get(key) for key in ('source_kind', 'has_engineer_guidance',
                    'original_generation_limits', 'continuation_budget', 'recovery_stage_budget',
                    'legacy_metadata', 'observed_main_model_calls', 'family_group')},
                'trajectory_file': row['trajectory_file'], 'trajectory_sha256': row['trajectory_sha256'],
                'conditions': row['conditions'], 'duplicate_task_ids': self.duplicates.get(n, []),
                'actual_guidance': guidance,
            }
            if trajectory.get('source_text_normalization'):
                trajectory['training_source']['source_text_normalization'] = trajectory['source_text_normalization']
            yield trajectory


def load_training_set(root):
    sources = TrainingSources(root)
    return sources.manifest, sources
