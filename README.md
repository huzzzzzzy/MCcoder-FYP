# MCCoder FYP Run Package

This package includes the 186-task WMX3 benchmark, six experiment implementations, evaluation scripts, retrieval resources, and a Windows VM receiver. Copy the entire directory to the evaluation host and run the commands below from the package root. MCCoder generates WMX3 C++ programs from task instructions, submits them to a Windows VM for compilation and execution, and collects the results.

## 1. Install Evaluation Dependencies

On a macOS or Linux evaluation host, open a terminal in the package root. Install Python 3.10.20, Node.js, and ripgrep (`rg`). Local checks used Node.js 25.8.1 and ripgrep 15.2.0. The Harness workspaces support Node.js 22.x starting at 22.19, as well as Node.js 24 and later. The Python requirements cover M1–M6.

```sh
python3.10 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Install the Harness workspace for each method you plan to run. M5 uses the M4 workspace. M6 uses the workspace bundled in its own directory. The first installation requires access to the Python and npm package registries. M1 requires only the Python dependencies.

```sh
# M2
(cd experiment/shared/deepseek_harness/M2/harness_agent && npx --yes pnpm@10.33.2 install --frozen-lockfile)

# M3
(cd experiment/shared/deepseek_harness/harness_agent && npx --yes pnpm@11.7.0 install --frozen-lockfile)

# M4 and M5
(cd experiment/shared/deepseek_harness/M4/harness_agent && npx --yes pnpm@10.33.2 install --frozen-lockfile)

# M6
(cd experiment/M6/agent_base/harness_agent && npx --yes pnpm@10.33.2 install --frozen-lockfile)
```

Each workspace includes source code, built runtime files, and a pnpm lockfile. The install commands create `node_modules` for your host. [Python dependencies](requirements.txt)

## 2. Configure Model Access and the Windows VM

```sh
cp .env.example .env
```

Edit `.env` in the package root. The default generation model is `deepseek-v4.1-flash`, which uses `DEEPSEEK_API_KEY`. To use an OpenAI-compatible generation service, set `COMPAT_BASE_URL` and `COMPAT_API_KEY` and run the evaluator with `--llm-provider openai-compatible --model-name <model-id>`.

M1, M2, and M3 use `text-embedding-3-large` with 3,072 dimensions for SDK vector queries. M4 uses the same embedding model for experience queries. Configure the compatible endpoint for any vector queries your run uses, including when DeepSeek handles generation. M1 checks that the embedding endpoint matches the one recorded when its index was built. Set the API base URL through `/v1`. The client appends `/embeddings`. [M1 vector index manifest](experiment/M1/vector_database/wmx3_cpp_both_sdk37/build_manifest.json) · [Shared vector index manifest](experiment/shared/vector_database/wmx3_knowledge_sdk37_r2/build_manifest.json)

Install WMX3 SDK 3.7 and MSVC on the Windows VM and start the receiver. Set `WMX3_VM_HOST`, `WMX3_VM_PORT`, and `WMX3_VM_TOKEN` to the VM's IP address, listening port, and shared token. Environment variables already set in the process take precedence over values in `.env`. [Windows VM receiver setup](WMX3_Communication/README.md)

## 3. Run an Evaluation

```sh
python eval_test.py --help
python eval_test.py --agent m2 --start-id 1 --end-id 1 --sample-size 0
```

Replace `m2` with `m1`, `m3`, or `m4` to run another method. M3 and M4 update external memory after each task by default and save it in the current run directory. Use `--workers 1` for these methods. Set `M3_MEMORY_MODE=frozen` or `M4_MEMORY_MODE=frozen` to run the corresponding method with fixed memory.

The default dataset is `datasets/MCCoder_186_Tasks`. It includes task instructions, reference code, and reference logs. With a task ID range specified, `--sample-size 0` runs every task in that range. Results are written to `run_results/<method>/<model>-<method>/task<id>/` by default. Use `--output-dir` to set a different output root. [Evaluation entry point](eval_test.py) · [Evaluation core](evaluation_core.py) · [Dataset](datasets/MCCoder_186_Tasks/)

## Methods and Runtime Resources

M1 through M5 form the knowledge and experience learning track. M1 and M2 are independent-task baselines, M3 and M4 reuse experience across tasks, and M5 tests whether that experience transfers when the solver model changes. M1 through M4 use DeepSeek V4.1 Flash as the default solver. M5 uses Flash to collect the initial experience and assigns the selected target model to the transfer comparison. M6 is the task-solving and visual reporting track.

| Method | Task workflow | Resources |
| --- | --- | --- |
| M1 | Breaks down the task, retrieves SDK documentation using vector search and BM25, then generates, runs, and repairs the code. | [M1](experiment/M1/README.md) · [2,074 SDK 3.7 vectors](experiment/M1/vector_database/wmx3_cpp_both_sdk37/) |
| M2 | Looks up SDK documentation as needed, generates and repairs code, and performs an independent semantic review after execution. | [M2](experiment/M2/README.md) · [Shared modules and index](experiment/shared/) |
| M3 | Runs ReasoningBank on its bundled solver base. It starts with empty memory by default, distills experience after each task, and retrieves it for later tasks. | [M3](experiment/M3/README.md) · [M3 solver base](experiment/M3/M3_base/) |
| M4 | Starts with empty experience memory, consults SDK documentation, and performs semantic review and repair. In online mode, it updates the experience graph after each task. | [M4](experiment/M4/README.md) · [M4 documentation snapshot](doc/WMX3_SDK_3.7_M4_Snapshot/README.md) |

The package ships with 186 tasks. On its first run, M4 builds its graph from the SDK documentation with zero initial experiences. It saves any experience learned online in the current run directory.

## M5 Cross-Model Experience Transfer

M5 uses the bundled M4 runtime and SDK snapshot to test whether a target model benefits from experience collected by Flash. It also supports a per-task cascade from Flash to Pro to GPT‑6.2 Sol. Its original 12 development prompts are included under `datasets/M5_Development/` and accessed through a separate stage-based entry point. Preview the default source stage with the command below. See the [M5 guide](experiment/M5/README.md) for the comparison, continuation, and cascade stages.

```sh
python -m experiment.M5.run --output run_results/M5/model_upgrade_pilot
```

The December 7 pilot completed the source stage and both transfer comparison arms on tasks 53, 54, and 104. [M5 local results index](run_results/M5/README.md) · [Three-task comparison](run_results/knowledge_demo_20261207/README.md)

## M6 Task Solving and Visual Reporting

M6 uses its own DeepSeek Harness and reporting tools. In solve mode it searches the local SDK 3.7 Markdown, generates C++, submits it through the FYP package's Windows VM receiver, and creates a one-page PDF and a Markdown report from the returned evidence. Use `--run LABEL=PATH` to report on saved runs. M6 also provides a separate HAM-RAG entry point for text and image retrieval. [M6 guide](experiment/M6/README.md)

```sh
python experiment/M6/report_agent.py --solve --task-id 175 --model deepseek-flash
```

In the saved Task 175 run, M6 generated the candidate and reported MSVC error `C2039` at `Program.cpp` line 585. Compilation failed, so there was no execution trace. Tasks 21 and 73 are earlier VM examples that passed compilation, execution, and strict trajectory comparison. Their independent semantic review status is unknown. Runs are saved under `run_results/M6/runs/` by default. [Local results index](run_results/M6/README.md) · [Task 175 PDF](run_results/M6/runs/task-175/20261206T190503Z-solve-175/report.pdf)

## FYP Presentations

- Continual learning · [Student brief](report/MCCoder_FYP_Continual_Learning_Student_Brief.pptx) · [Full deck](report/MCCoder_Continual_Learning_APIEMS_Style.pptx)
- Visual reporting · [Student brief](report/MCCoder_FYP_Visualization_Student_Brief.pptx) · [Full deck](report/MCCoder_Visualized_Results_APIEMS_Style.pptx)

## WMX3 SDK 3.7 Resources

- [Markdown reference](doc/WMX3_SDK_3.7_Markdown/README.md) organized into API documentation and programming guides.
- [Illustrated Markdown reference](doc/WMX3_SDK_3.7_Illustrated_Markdown/index.md) with figures from the original manual and a [one-page summary of version changes](doc/WMX3_SDK_3.7_Illustrated_Markdown/migration.md).
- [Project-built CHM reference](doc/WMX3_SDK_3.7_Project_Reference.chm) and [offline functional knowledge graph](doc/WMX3_SDK_3.7_Reference/index.html).
- [WMX3 SDK 3.7 installer for Windows](doc/20260910_WMX3_v3.7u0.1_Win_64bit.zip).
