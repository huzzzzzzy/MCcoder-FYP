# Task 64 Engineering Guidance After the Revised 24-Step Run

Prepared on 2026-10-23 for dataset version `2026-10-23-v6-group64-continuous`. It addresses the session and `Program.cpp` at the end of the [latest M2 rerun](../../runs/deepseek-v4-flash-M2/_batch_evidence/task64_rerun_continuous_20261023/README.md).

The entry point is [task64_resume_zh.txt](task64_resume_zh.txt). Use it with the revised task statement, current source, and a copy of the original session that reached its 24-step limit. Configure an additional step budget separately to continue that session.

## Basis for the Guidance

At the stopping point, the candidate had four preparatory edits, an empty task body, and zero submissions in 24 steps. The guidance identifies the correct SDK documentation path and fields for `AxisSelection` and directs the solver to put the plan developed at step 23 into the source file. It calls for a complete path of 21 forward and 21 reverse segments, a shared trapezoidal profile, one motion command, a finite wait, a final hold of at least 50 ms, and actual compilation and execution feedback.

Construct the reverse path using the original start point of each corresponding forward segment. Keep the arc through-points specified in the task. The prompt allows additional lookups when needed and leaves the number of lookups and exact submission step to the solver.

## Version and Run Scope

This guidance was written after the latest unguided 24-step rerun. It was used in the separate continuation of the revised session documented below. The earlier failed 24-step session ran without it.

The [earlier Task 64 guidance](../recovery_guidance_20261022/tasks/task64_resume_zh.txt) applies to the old task statement and candidate. It addresses the ambiguity between an arc center and a through-point, and the earlier forward and reverse path code. Its text and run evidence were preserved. Use this directory's revised prompt to continue the current session so the two versions remain distinct.

The initial drafting phase saved the guidance and source manifest while preserving `Program.cpp`, the task statement, reference data, M2's default prompts, and existing results. That phase made zero model API calls and zero VM submissions. The later live continuation saved its inputs, code, feedback, logs, and added steps separately from the original unguided result. [Guidance manifest and run evidence](guidance_manifest.json)

## Use in the Revised Session on 2026-10-23

The guidance was injected as an actual input in [task64_continuous_guided_20261023](../../recovery/task64_continuous_guided_20261023/README.md), which continued a copy of the original 24-step session. The SHA of the guidance matched the injected input. The continuation added five steps for a total of 29 and made one submission. Compilation, execution, and strict offline scoring passed. DTW was `0.0` for `CMDPOS2`, `CMDPOS4`, and `CMDPOS5`. The continuation made five main calls, zero compaction calls, and one submission, which produced one live VM run. It used 160,697 new tokens beyond the original 24 steps.

The prompt text, M2 default prompts, original baseline, and earlier recovery records were preserved. The continuation combined engineering guidance with an additional step budget, so the effect of guidance alone remains undetermined.
