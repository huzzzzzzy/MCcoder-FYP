"""Use the unified evaluator with M4 selected explicitly."""
import runpy
import sys

if any(arg == "--agent" or arg.startswith("--agent=") for arg in sys.argv[1:]):
    raise SystemExit("python -m experiment.M4 already selects --agent m4")
sys.argv = [sys.argv[0], "--agent", "m4", *sys.argv[1:]]
runpy.run_module("eval_test", run_name="__main__")
