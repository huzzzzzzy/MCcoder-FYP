"""Test import setup for the M2 experiment embedded in the Harness repository."""

from __future__ import annotations

from pathlib import Path
import sys


PROJECT_ROOT = next(
    root for root in Path(__file__).resolve().parents
    if (root / "eval_test.py").is_file() and (root / "experiment/shared").is_dir()
)
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
