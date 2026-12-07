"""Run the standalone FYP evaluations for M1, M2, M3 and M4."""

import argparse
from pathlib import Path


ROOT = Path(__file__).resolve().parent
DATASET = ROOT / "datasets/MCCoder_186_Tasks"
OUTPUT = ROOT / "run_results"
METHODS = ("m1", "m2", "m3", "m4")


def fyp_path(value):
    return str((ROOT / Path(value).expanduser()).resolve())


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--agent", required=True, type=str.lower, choices=METHODS)
    parser.add_argument("--model-name", help="Model ID, comma-separated IDs, or all")
    parser.add_argument("--llm-provider", default="deepseek")
    parser.add_argument("--model-config", type=fyp_path)
    parser.add_argument("--dataset-path", type=fyp_path, default=str(DATASET),
                        help="Numbered task JSON directory. Default: datasets/MCCoder_186_Tasks")
    parser.add_argument("--output-dir", type=fyp_path, default=str(OUTPUT),
                        help="Output root. Default: FYP_Reference/run_results")
    parser.add_argument("--start-id", type=int)
    parser.add_argument("--end-id", type=int)
    parser.add_argument("--sample-size", type=int, default=5, help="Use 0 for all eligible tasks")
    parser.add_argument("--seed", dest="random_seed", type=int)
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--continue", dest="continue_failed", action="store_true", help="M2 only")
    parser.add_argument("--max-steps", type=int, help="M2, M3, and M4 only")
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--task-split-manifest", type=fyp_path)
    parser.add_argument("--task-split", choices=("train", "test", "all"))
    parser.add_argument("--task-order", choices=("task-id", "difficulty"), default="task-id")
    parser.add_argument("--difficulties", nargs="+", type=int, choices=(1, 2, 3))
    options = vars(parser.parse_args(argv))
    agent = options.pop("agent")
    model = options.pop("model_name")
    try:
        if not Path(options["dataset_path"]).is_dir():
            raise FileNotFoundError(f"Dataset directory not found: {options['dataset_path']}")
        import evaluation_core as engine
        with engine.llm_connection.use_config(options["model_config"]):
            models = engine.parse_model_names(model, options["llm_provider"])
        engine.run(agent_names=[agent], model_names=models, **options)
    except (FileNotFoundError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
