# M6 WMX3 Solver and Report Agent

M6 can solve a dataset task, submit the generated candidate to the Windows VM, and produce a visual report from the returned evidence. It also generates reports from saved runs.

## Solve and report a task with M6

Install the [Python dependencies](../../requirements.txt) and the bundled M6 Harness from the FYP root and configure `DEEPSEEK_API_KEY` and the [Windows VM receiver](../../WMX3_Communication/README.md).

```sh
(cd experiment/M6/agent_base/harness_agent && npx --yes pnpm@10.33.2 install --frozen-lockfile)
python experiment/M6/report_agent.py --solve --task-id 175 --model deepseek-flash
```

M6 reads the task, searches the bundled SDK 3.7 Markdown locally, and generates its own task function. It inserts the function into the dataset's device and logging template, submits the resulting program to the configured Windows VM, then analyzes the returned build and run evidence. The solver and report stages use M6's own Harness and tools, with no imports from M1–M5. The FYP package's shared WMX3 transport handles the VM submission. Solve mode uses local Markdown search. Use the separate HAM-RAG workflow below for multimodal SDK retrieval.

The run saves each SDK search under `evidence/`, the generated fragment under `workspace/Solution.cpp`, and the exact submitted program and execution record under `candidate/task<ID>/`. It writes both a Markdown report and a single-task PDF. A compile failure still reaches the reporting stage and shows the compiler diagnostic and source line when recorded. A failed agent or provider call is recorded separately in `run_manifest.json` and the Harness session. The manifest's report status does not imply the candidate passed.

In the saved Task 175 example, the VM returned MSVC error `C2039` for `CoreMotion::AxisStatus` at line 585 of the submitted `Program.cpp`. The VM stopped at compilation, and M6 produced the report from the build evidence. [PDF](../../run_results/M6/runs/task-175/20261206T190503Z-solve-175/report.pdf) · [Markdown](../../run_results/M6/runs/task-175/20261206T190503Z-solve-175/report.md) · [VM execution record](../../run_results/M6/runs/task-175/20261206T190503Z-solve-175/candidate/task175/execution_report.json)

## HAM-RAG text and image retrieval

M6 reads the illustrated WMX3 SDK 3.7 reference and adapts it for HAM-RAG's text and contextual image indexes. The upstream source and the indexing changes used by M6 are bundled under [HAM-RAG](HAM-RAG/).

- Upstream repository [MCCodeAI/HAM-RAG](https://github.com/MCCodeAI/HAM-RAG)
- Source revision [6a96b9d](https://github.com/MCCodeAI/HAM-RAG/commit/6a96b9de36c5c62ed3928ae51f932fdfe892b002) from main
- Upstream setup and license [README](HAM-RAG/README.md) · [AGPL-3.0](https://github.com/MCCodeAI/HAM-RAG/blob/6a96b9de36c5c62ed3928ae51f932fdfe892b002/LICENSE.txt)

### Inspect the WMX3 corpus

Run the commands from the FYP package root after installing the shared [Python dependencies](../../requirements.txt). The default input is the bundled [illustrated SDK 3.7 reference](../../doc/WMX3_SDK_3.7_Illustrated_Markdown/index.md). The first command checks the full corpus and the second prints one page with its Markdown body and image records.

```sh
python experiment/M6/wmx3_index.py
python experiment/M6/wmx3_index.py --page guide/motion/linear-interpolation--5250cbed39.md
```

The adapter walks `api/` and `guide/` recursively and retains each topic's corpus-relative path. It skips navigation pages and the repeated Doxygen logo. Each figure resolves relative to its source Markdown page. The image index uses the topic title, table-of-contents path, and page context because the source puts figures at the end of the page. Inspecting the corpus requires only the Markdown parser and local files.

### Build the HAM-RAG indexes

Use the same Python 3.10 environment from the FYP setup. For first-time configuration, copy the [FYP environment template](../../.env.example) from the package root.

```sh
cp -n .env.example .env
```

Set `COMPAT_BASE_URL` and `COMPAT_API_KEY` in the FYP root `.env` for `text-embedding-3-large`. The build embeds the Markdown passages and uses the completed summaries in `run_results/M6/image_summaries/results.json` for image vectors. Use `--summaries PATH` to supply another results file. The build checks the source page and image path for each summary before calling the embedding endpoint. Existing process environment variables take precedence over file values.

The WMX3 indexes use 3,072-dimensional API embeddings and locally computed sparse term weights for hybrid retrieval.

```sh
python experiment/M6/wmx3_index.py --build
```

The build publishes `ContextText2Vec.db`, `SummaryImg2Vec.db`, and `wmx3_manifest.json` under `HAM-RAG/VectorDatabase/wmx3_sdk37/` after both record counts are verified. The manifest records the summary file hash and the embedding usage reported by the API. To try only the [Linear Interpolation page](../../doc/WMX3_SDK_3.7_Illustrated_Markdown/guide/motion/linear-interpolation--5250cbed39.md), pass both `--page` and a new `--output` directory.

WMX3 index answers use `deepseek-flash` with `DEEPSEEK_API_KEY` unless `M6_VISION_MODEL` selects a different model. The default DeepSeek endpoint is `https://api.deepseek.com`. Set `DEEPSEEK_BASE_URL` to override it.

## Generate a visual report from saved MCCoder runs

The [M6 report agent](report_agent.py) uses its local [DeepSeek Harness](agent_base/harness_agent/), [report prompt](agent_base/reporting/report_prompt.md), [native tools](agent_base/reporting/report_plugin.ts) and [WMX3 log parser](agent_base/mceval_metrics.py). Run the report workflow through `report_agent.py`.

Use the same Python and Harness setup as [solve mode](#solve-and-report-a-task-with-m6). Set `DEEPSEEK_API_KEY` in your shell, `experiment/M6/.env`, or the FYP `.env`.

For a single dataset task, give the agent its ID. It reads the original instruction and log signals, then selects the evidence and figures for the report. A single-task report with at most one candidate run includes `report.pdf`, a one-page brief with the task, the saved C++ when available, and the recorded status and evidence links.

```sh
python experiment/M6/report_agent.py --task-id 21 --model deepseek-flash
```

This can inspect the dataset reference recording. Add `--run LABEL=PATH` to report on a saved candidate. The PDF uses a cited plot with candidate data when available and otherwise shows the saved status or diagnostic. Add `--prompt` to focus the report on a specific question.

To submit an existing candidate to the configured Windows VM and report in the same invocation, add `--candidate-cpp PATH`. For a fragment, also name the function taking a `wmx3Api::CoreMotion&` and returning `int`. M6 uses the dataset's device setup and logging template and saves the input source and exact submitted program under `candidate/task<ID>/` inside the report folder.

```sh
python experiment/M6/report_agent.py --task-id 21 --model deepseek-flash \
  --candidate-cpp path/to/Solution.cpp --entry-function StartAndWaitLinearIntpl
```

From the FYP root, point each `--run` argument at a saved model-run directory that directly contains `task<ID>` directories. Use run directories produced from the same dataset revision. Pass `--dataset PATH` if they use a dataset other than the bundled 186-task set.

```sh
python experiment/M6/report_agent.py \
  --run baseline="path/to/baseline" \
  --run variant="path/to/variant" \
  --prompt "Compare the two methods on their shared tasks. Explain one case with a motion plot and write the report in Chinese."
```

Use one `--run` for a single-run report. M6 runs without a fixed model-step limit by default, with context compaction for longer sessions. Set `--max-steps N` if you want to cap a particular run.

Omit `--output-dir` to save a new bundle under `run_results/M6/runs/task-NNN/<run-id>/` when `--task-id` is set, or under `run_results/M6/runs/multi-task/<run-id>/` otherwise. The run ID includes a UTC timestamp, the run mode and a unique suffix. An explicit `--output-dir` must point to a new directory and uses the same bundle layout.

Open the printed report path or inspect `run_manifest.json` for the inputs, model, status and available artifacts. Once a bundle has started, the manifest is updated to `completed`, `failed` or `interrupted`; an abrupt process termination can leave it at `running`. The manifest status describes report generation. The task execution results are recorded in `evidence/` and, for submitted candidates, in `candidate/task<ID>/execution_report.json`.

The bundle contains `report.md`, `report.pdf` for a single task with at most one run, `figures/`, `evidence/`, `workspace/` for scripts and notes, and `harness_sessions/`. A VM submission also puts the submitted code and returned logs under `candidate/task<ID>/`. The [local results index](../../run_results/M6/README.md) lists saved examples when available.

When using the M6 folder on its own, install the FYP Python requirements, install the Harness dependencies in `agent_base/harness_agent`, and run `python report_agent.py` from M6 with `--dataset PATH` and `--run LABEL=PATH` for the input data.

| Native tool | Purpose |
| --- | --- |
| `compare_runs` | Count compilation, execution and review outcomes separately over the intersection of task IDs, and save per-task sources and counts. |
| `get_task_evidence` | Read the task instruction, available trace signals and endpoints, outcomes, and limited diagnostic and review excerpts. |
| `plot_trace` | Use `signals` to align motion and I/O on the same cycle axis. Use `x_signal` and `signal` for a two-axis path. Include reference and candidate traces where available. |
| `plot_comparison` | Chart the outcome counts or percentages of matched tasks. Store the corresponding Python script and data under `workspace/charts/` so the chart can be regenerated. |
| `write_workspace_file`, `read_workspace_file` | Save and read source code, notes or other text files inside the current run's workspace. |
| `render_report` | Verify evidence links, export Markdown, and render a one-page PDF for a single task. |

The source JSON contains file paths and SHA-256 hashes. Keep the inputs available when auditing the report. Set `M6_PDF_FONT` to a local TrueType font for custom Chinese typography. [FYP visualization reading and evaluation plan](../../paper/Topic_2_Visualization_and_Reporting/FYP_Visualization_Reading_List.md)
