# Task-Specific Engineering Guidance for 15 Training Tasks That Failed to Compile

**Status. The 15 English prompts were used in this recovery batch. Eleven tasks executed successfully, and nine both executed successfully and passed strict scoring.** The injected prompts were in English. The original Chinese drafts are preserved in `archive/zh_v1/`. Each prompt combines the current task statement, saved candidate source, recorded compilation or execution feedback, and the session's stopping point. The original snapshot of 77 successful and 15 failed tasks is retained. See the recovery run records for updated training-source counts.

## Task Prompts

| Task | Steps used / submissions | Guidance focus | Prompt |
| --- | --- | --- | --- |
| 19 | 24 / 2 | Fix the I/O type alias and preserve five 200 ms high pulses on Output1.1. | [Guidance](tasks/task19_resume_en.txt) |
| 38 | 24 / 1 | Fix the I/O event type. Keep ID 5, the +130 relative move on Axis8, and the wait for the actual trigger. | [Guidance](tasks/task38_resume_en.txt) |
| 40 | 24 / 1 | Adapt the trigger command. Keep the Axis0 100 ms condition and the −66.6 → +66.6 move. | [Guidance](tasks/task40_resume_en.txt) |
| 44 | 24 / 1 | Preserve two-axis interpolation. Fix the trigger binding for the Axis8 move to 200 and the completion check. | [Guidance](tasks/task44_resume_en.txt) |
| 49 | 23 / 3 | Remove probes and disabled code. Restore the Axis9 target of 180 and the four-stage speed changes. | [Guidance](tasks/task49_resume_en.txt) |
| 75 | 24 / 1 | Recover the Normal E-CAM task body from unsubmitted changes and adapt the table and start interfaces. | [Guidance](tasks/task75_resume_en.txt) |
| 77 | 22 / 3 | Remove the WrongType probe. Preserve the Periodic table, single-turn configuration, and restoration. | [Guidance](tasks/task77_resume_en.txt) |
| 78 | 19 / 3 | Recover the complete template and the first complete candidate in the session from the 783-byte probe state. | [Guidance](tasks/task78_resume_en.txt) |
| 89 | 24 / 2 | Finish renaming the callPso helper. Keep the bounded retry for 1557 and the LessThan PSO. | [Guidance](tasks/task89_resume_en.txt) |
| 111 | 24 / 1 | Submit the corrected enum, then check the six-segment task, buffer completion, and 1.5 s spline. | [Guidance](tasks/task111_resume_en.txt) |
| 141 | 24 / 1 | Fix the later segment's trigger binding for −500. Retain the +100 conditional event and report its observed state. | [Guidance](tasks/task141_resume_en.txt) |
| 143 | 24 / 1 | Keep the later segment at −300 and the event guard. Fix the binding and report the conditional event state. | [Guidance](tasks/task143_resume_en.txt) |
| 200 | 24 / 1 | Fix the I/O signature. Keep Output1.0, ID 2, and the Axis9 relative move of +140. | [Guidance](tasks/task200_resume_en.txt) |
| 203 | 24 / 1 | Fix the I/O type and wait for automatic event deletion. Keep Output0.3, ID 5, and the Axis12 relative move of −200. | [Guidance](tasks/task203_resume_en.txt) |
| 204 | 24 / 1 | Fix the I/O type and remove the misplaced event options from the motion parameters. Keep the relative move of −220. | [Guidance](tasks/task204_resume_en.txt) |

## Conditions for Use

Resume the original session in an isolated copy while retaining the task statement, session history, code, and feedback from every original submission. Recheck the source, session, and task hashes in the manifest. Resume with the runtime task ID recorded there. Preserve the original session's historical ID when mapping it to the unified dataset ID.

The recommended limit is 24 additional primary generation steps per task, based on the actual number of steps in the original session. The common case is 24 → 48. The limits for Tasks 49, 77, and 78 are 23 → 47, 22 → 46, and 19 → 43, respectively. The first-submission target of 2–8 new steps is intended to keep implementation moving. A submission should implement the task and avoid empty templates, probes, and reduced requirements.

Declare the additional submission and standard repair budgets in the runner. Tasks 49, 77, and 78 each made three original submissions and exhausted their standard repair budgets. Specify the budget for the new run for each remaining task as well. Three additional submissions require an explicit new allowance. Appending a prompt to a completed session leaves its budget unchanged. These files describe the guidance and budget, which the runner applies separately.

For Tasks 75, 89, and 111, the current source differs from the source in the last submission. The prompts distinguish earlier errors from changes still awaiting verification. Evaluate the current source with a fresh build.

## Static Verification and Scope

The preparation checked each prompt against its task ID, current task statement, source, and session, along with 49 code anchors, 27 API references, and the hashes of 904 original source and data files. The subsequent recovery batch ran with explicit authorization. Actual usage and outcomes are recorded with the runs. The training task statements, reference files, baseline code, and scores were retained.

As requested, the review ended before inspecting the Windows SDK headers. The exact replacement signatures for trigger bindings and the E-CAM table and start interfaces still require targeted confirmation. The prompts identify these signatures as open questions. Static verification confirms how the sources support the guidance. A successful build and execution require a separate run.

The prompts were prepared without the 15 reference programs, their canonical logs, or the 11 earlier successful candidates as answers. They preserve the task structure and valid parameters in the original source, with effectiveness determined by later compilation and execution.

[Task sources and budget manifest](guidance_manifest.json) · [Source and error anchors](engineer_reviews.json) · [Static verification](verification.json) · [Current training index](../../../../datasets/training_experience/training_records.json)
