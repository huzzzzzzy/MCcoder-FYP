# M3 ReasoningBank for WMX3

M3 runs on the [bundled solver base](M3_base/), which provides prompts, SDK retrieval, code generation, compilation, execution, and independent review. ReasoningBank extracts experience from successful and failed trajectories. Once it has accumulated experience, it retrieves the most similar source task by default and inserts that task's experience into the system prompt. Model weights stay fixed.

Run from the FYP package root. See the [run package guide](../../README.md) for installation and configuration.

```sh
python eval_test.py --agent m3 --start-id 1 --end-id 1 --sample-size 0 --workers 1
```

M3 starts with empty memory by default. Online mode updates the current run's memory after each task. Set `M3_MEMORY_MODE=frozen` to freeze memory and use `M3_INITIAL_MEMORY` to point to a compatible initial memory store. The default output directory is `run_results/M3/<model>-M3/`.

## MaTTS

M3 runs a single trajectory by default. Set `M3_MATTS_MODE=parallel` and `M3_MATTS_K=3` to run three independent candidates. Set `M3_MATTS_MODE=sequential` and `M3_MATTS_K=3` for an initial solve followed by two self-checks in the same session. Set the step limit per candidate or round with `--max-steps`. Candidates share the memory available at the start of the task. M3 learns after the entire task ends. Each task's MaTTS records are stored in `task<id>/matts/`.

The implementation retains the upstream ReasoningBank prompts for experience extraction and its self-evaluation setup. It adapts the observation and execution steps to WMX3. The upstream source is pinned to commit `ed80611788292ea739f1effd31f16c53823b8a0d` and uses the Apache-2.0 license.

[Runtime configuration](config.json) · [Evaluation entry point](implementation/mccoder/src/app_MCCoder_M3_eval.py) · [Upstream source manifest](implementation/mccoder/vendor/reasoning_bank/UPSTREAM.json)
