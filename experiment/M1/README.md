# M1 MCCoder Baseline for FYP

M1 breaks a task into subtasks and searches WMX3 reference material with vector retrieval and BM25. It then generates, submits, and executes the C++ program. If execution fails, M1 follows its existing repair workflow. [Evaluation implementation](implementation/app_MCCoder_M1_eval.py) · [Runtime prompts](prompts/) · [Prompt library copy](implementation/prompt_library/)

## Run Task 1

Run the following command from the FYP package root. See the [run package guide](../../README.md) for dependency installation and Windows VM configuration.

```bash
python eval_test.py --agent m1 --start-id 1 --end-id 1 --sample-size 0
```

- The default dataset contains tasks 1–186. Setting `--sample-size 0` runs every task in the requested range. [FYP dataset](../../datasets/MCCoder_186_Tasks/)
- The default generation model is `deepseek-v4.1-flash`. Use `--model-name` to select another model. The default DeepSeek route uses `DEEPSEEK_API_KEY`.
- The runtime loads `.env` from the FYP package root. Existing environment variables take precedence. Embedding queries use `COMPAT_BASE_URL` and `COMPAT_API_KEY`, and the service endpoint must match the build manifest. [Vector database build manifest](vector_database/wmx3_cpp_both_sdk37/build_manifest.json)
- Compilation and execution require the WMX3 receiver in a Windows VM. Set `WMX3_VM_HOST`, `WMX3_VM_PORT`, and `WMX3_VM_TOKEN` to connect. [Communication code](../../WMX3_Communication/)

## SDK 3.7 Retrieval Index

The default index is `wmx3_cpp_both_sdk37`. It contains **2,074 vectors** rebuilt from the `sdk37-r3` corpus, including 1,461 API entries, 447 guide entries, and 166 C++ example entries. Document and query embeddings use the 3,072-dimensional `text-embedding-3-large` model through the OpenAI-compatible route. M1 combines vector and BM25 results. [Local vector index](vector_database/wmx3_cpp_both_sdk37/) · [SDK 3.7 corpus](../../doc/WMX3_SDK_3.7_Markdown/README.md)

Live retrieval through the FYP M1 entry point returned the matching SDK 3.7 API signature as the top result for both `StartLinearIntplPos` and `StartPathIntplWithRotation`. Validation of the rebuilt index covered retrieval. The full generation, compilation, and execution evaluation remains pending. [Retrieval verification](vector_database/wmx3_cpp_both_sdk37/build_manifest.json)

## Output

Task 1 with the default model writes to `FYP_Reference/run_results/M1/deepseek-v4.1-flash-M1/task1/`. The task directory contains generated code, retrieval results, the execution report, and the task status. The model directory's `log.txt` summarizes the batch. The task directory's `llm_calls/` records decomposition, generation, and repair calls, along with token usage returned by the service. Use `--output-dir` to set another output root. [FYP results directory](../../run_results/)
