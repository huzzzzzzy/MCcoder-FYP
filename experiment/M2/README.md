# M2 SDK Retrieval and Independent Review

M2 consults the WMX3 SDK 3.7 Markdown reference and C++ examples as needed, generates and repairs code in the Harness, and compiles and executes it in the Windows VM. A separate review model checks whether the code and execution evidence meet the task requirements. M2 solves each task independently.

Run from the FYP package root. See the [run package guide](../../README.md) for installation and configuration.

```sh
python eval_test.py --agent m2 --start-id 1 --end-id 1 --sample-size 0
```

- Use `--max-steps` to set the cumulative generation-step budget per task. Use `--continue` to resume eligible failed tasks.
- The default output directory is `run_results/M2/<model>-M2/task<id>/`.
- Runtime settings are in [config.json](config.json). Review settings are in [review_config.json](review_config.json).

[Evaluation implementation](implementation/mccoder/src/app_MCCoder_M2_eval.py) · [SDK documentation](../../doc/WMX3_SDK_3.7_Markdown/) · [Shared index](../shared/vector_database/wmx3_knowledge_sdk37_r2/)
