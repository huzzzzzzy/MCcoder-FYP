# M5 Staged Model Switching and Experience Transfer

FYP M5 is adapted from M5 in the main project and uses the FYP package's M4 Harness, experience graph, and SDK 3.7 documentation snapshot. Flash first accumulates experience on its own. The same target model then solves each comparison task using the Flash snapshot in one condition and an empty experience store in the other. Each target model starts an independent branch from the same Flash snapshot. Flash performs semantic review, experience extraction, and experience review throughout the experiment. The solver has up to 24 steps per task.

| Stage | Development tasks | Behavior |
| --- | --- | --- |
| `source` | 132, 234, 26, 97, 63 | Flash starts with empty memory, scores each task before learning from it, and registers the published snapshot at the end. |
| `comparison` | 157, 287, 140, 80, 70 | The target model solves each task with the Flash snapshot and with an empty experience store. Both conditions are read-only and alternate which runs first. |
| `continuation` | 49, 232 | The target model starts a separate online branch from the Flash snapshot. The stage checks whether Task 232 reads the version produced after Task 49. |

The first 12 development tasks in the main project provide the task order. The original prompts and task sequence are in the separate [M5 development dataset](../../datasets/M5_Development/), which defines the task IDs and prompts. The development set retains the frozen split manifest and prompt hashes. The first three stages total 17 solves. Each additional target model requires 10 paired solves and two online solves for that model. The comparison tasks are excluded from learning. If the Flash stage produces no approved experience, M5 saves its results and pauses the transfer comparison.

## Run

Run from the `FYP_Reference` root. Follow the [run package guide](../../README.md) to install Python dependencies and the M4 Harness and configure the models, embedding service, and Windows VM. Local development uses the `test-2` environment. The commands below preview the task order and model roles.

```sh
python -m experiment.M5.run --output run_results/M5/model_upgrade_pilot
python -m experiment.M5.run --output run_results/M5/model_upgrade_pilot \
  --stage comparison --target-model gpt-6-luna
python -m experiment.M5.run --output run_results/M5/model_upgrade_pilot \
  --stage continuation --target-model gpt-6-luna
```

Set `--target-model` to a model ID listed by the provider's API. The default is `deepseek-v4-pro`. Flash, the target models, and the fixed review and learning calls all use the `openai-compatible` route with the project's existing `COMPAT_BASE_URL` and `COMPAT_API_KEY`. Chat Completions is the default interface. The configured DeepSeek models keep their respective `high` reasoning setting and reasoning history format. `gpt-6-luna` uses Responses with `medium` reasoning. Use `--model-config` to override the model configuration for this route. [Default model routing](model_routes.json)

The [CloseAI Asia model catalog](model_catalog/) stores the original API model IDs by provider. The default route's `models` list matches the four catalogs. Use `--target-model` to select one of the listed IDs.

Run `source` first, followed by `comparison` and `continuation` for the same target model. Add `--call-api` to each command for a live run and use the same `--output` for all three stages. Changing `--target-model` creates a new branch that reuses the source snapshot. The `--call-api` flag invokes the models, embedding service, and Windows VM.

Use `--study-plan PATH` to specify a separate task sequence for a demonstration. The plan JSON lives alongside the task prompts and `split_manifest.json` and contains three task ID lists named `source`, `comparison`, and `continuation`. Each stage uses different task IDs. Use an empty list when there are no continuation tasks. All stages in a batch use the same plan.

## Per-Task Model Cascade

The `--stage cascade` option uses the experience snapshot published by `source` in the same batch to evaluate escalation on Tasks 157, 287, 140, 80, and 70. The default order is Flash → Pro → GPT-6.2 Sol, with a maximum of eight coding steps per tier and 24 steps per task. Edit the `cascade` array in `model_routes.json` to configure the order, model IDs, and tier budgets. Each ID must be listed in `models`.

Each task starts with Flash and stops when compilation, execution, and independent semantic review all pass. After a confirmed failure, the next tier starts a fresh session with the previous tier's actual diagnostics and a verifiable excerpt of the submitted task code. Provider or VM faults pause the run. An inconclusive semantic review leaves the task outcome undetermined. All tiers read the same frozen experience. Per-task attempts and escalation events go to `cascade/task<id>/`, and the summary goes to `cascade/summary.json`.

```sh
python -m experiment.M5.run --output run_results/M5/model_upgrade_pilot --stage cascade
```

## Results and Resuming Runs

The demonstration with Tasks 53, 54, and 104 completed the source stage and the paired Pro comparison. Both the inherited-memory and empty-memory arms passed execution and independent semantic review on all three tasks. [Local results index](../../run_results/M5/README.md)

- `plan.json` pins the task order, prompts, bundled M4 documentation and implementation, Flash route, and device identity. `source/snapshot.json` records the final published experience and the graph and index hashes.
- Each target model has its own `targets/<model>/` directory. The comparison arms keep their sessions and live traces in separate locations. The online stage copies the source experience store, then publishes later versions from the target model's own runs.
- `progress.json` records task status, memory identity, the experience entries actually read, submission count, elapsed time, and available usage data for each step. `summary.json` records paired wins and losses or experience growth. Passing requires both native execution and successful semantic review. Incomplete semantic reviews are recorded separately. Use the provider's billing records for actual costs.
- Rerunning the same stage with the original arguments checks saved results and skips registered tasks. FYP M4 runs complete tasks as units. If it encounters an unfinished task directory, it preserves the existing records and pauses the batch. Solver-channel or device faults also pause the run, with diagnostics saved in the task directory.
