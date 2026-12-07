# M4 Experience-First Graph Retrieval

M4 searches its experience graph first, then looks up SDK APIs, guides, and examples to fill gaps. After the program runs, an independent review checks its behavior. M4 can repair issues within the current task budget. In online mode, it saves the task result before extracting and reviewing experience, then updates the graph for that run.

Run from the FYP package root. See the [run package guide](../../README.md) for installation and configuration.

```sh
python eval_test.py --agent m4 --start-id 1 --end-id 1 --sample-size 0 --workers 1
```

M4 starts with zero experience by default. On the first run, it builds the graph from the bundled SDK documentation and creates `_initial_memory/` under the model directory. Online updates go to `run_results/M4/<model>-M4/_online_memory/`. Each task result goes to `task<id>/` under the same model directory. Set `M4_MEMORY_MODE=frozen` to keep the empty experience store fixed for the whole run.

The graph uses the bundled SDK 3.7 documentation snapshot. After initialization, M4 verifies the documentation against the graph manifest.

[Runtime configuration](config.json) · [Evaluation implementation](implementation/mccoder/src/app_MCCoder_M4_eval.py) · [Bundled documentation snapshot](../../doc/WMX3_SDK_3.7_M4_Snapshot/README.md)
