"""Read the single authoritative task split without opening any task answers."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re

PROJECT_ROOT = Path(__file__).resolve().parents[3]


def load_training_partition(reference, *, project_root=PROJECT_ROOT):
    if not isinstance(reference, (str, Path)) or not str(reference).strip():
        raise ValueError('Training manifest must reference the unified task split')
    path = Path(reference).expanduser()
    if not path.is_absolute():
        if '..' in path.parts:
            raise ValueError('Task split reference must be project-relative or absolute')
        path = Path(project_root) / path
    path = path.resolve()
    payload = path.read_bytes()
    split = json.loads(payload)
    if (not isinstance(split, dict)
            or set(split) != {'schema_version', 'dataset_sha256', 'train_task_ids', 'test_task_ids'}
            or type(split['schema_version']) is not int or split['schema_version'] != 1
            or not isinstance(split['dataset_sha256'], str)
            or not re.fullmatch(r'[0-9a-f]{64}', split['dataset_sha256'])):
        raise ValueError('Invalid unified task split manifest')
    train, test = split['train_task_ids'], split['test_task_ids']
    if (not isinstance(train, list) or not train or not isinstance(test, list) or not test
            or any(type(n) is not int or n < 1 for n in [*train, *test])
            or len([*train, *test]) != len(set([*train, *test]))):
        raise ValueError('Task split contains invalid, duplicate or overlapping IDs')
    return split, {'path': str(path), 'sha256': hashlib.sha256(payload).hexdigest()}
