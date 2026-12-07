# Task-Specific Engineering Guidance for 19 Training Tasks

Updated 2026-10-23. The original 19 prompts used `v2-task-specific-engineer`. Task 112 now uses v5.1, which aligns its parameters with the successful run. The other 18 prompt bodies retain their original text. Each prompt combines the task statement, candidate source code, the previous session's stopping point, and relevant API documentation. It identifies implementation gaps and structures worth preserving. The per-task files dispense with the generic workflow template.

The prompt design completed on 2026-10-22 was based on static review. Model calls, recompilation, and VM execution occurred only in the separately authorized recovery runs below. The design kept the original M2 code, task statements, default prompts, and scores intact.

After authorization to run a single task on 2026-10-22, Task 202 used this task-specific guidance in an isolated working copy. The run added 24 steps and made two submissions. The second submission compiled and ran successfully and passed the offline strict trajectory check. The original 24-step baseline was retained. [Task 202 pilot](../../recovery/guided_pilot_task202_20261022/README.md)

On 2026-10-23, Tasks 32 and 286 resumed their original sessions and added 2 and 7 steps, for totals of 26 and 31. Each needed one submission to compile, execute, and pass offline strict scoring. [Results for both tasks](../../recovery/guided_two_20261023/README.md)

The remaining 16 tasks resumed that day. All 16 compiled and executed, and 12 passed the strict trajectory check. The runs added 3–18 steps per task. Tasks 112, 231, 233, and 234 had yet to pass strict scoring. Across all 19 resumed tasks, 19/19 compiled and executed and 15/19 passed strict trajectory scoring. The original 24-step baseline records were retained. This batch used v2 as it existed at the time. Later Task 112 revisions appear below. [Results for the remaining 16 tasks](../../recovery/guided_remaining16_20261023/README.md) · [Recovery overview](../../recovery/README.md)

## Task Index

| Task | Task description | Guidance focus | Prompt |
| --- | --- | --- | --- |
| 32 | Four arc segments | Keep the four implemented semicircles and axis-group wait. Check the directions, angle units, and segment start points before the first submission. | [Task guidance](tasks/task32_resume_zh.txt) |
| 64 | Forward and reverse execution of a 21-segment 3D path | Resolve the semantic conflict caused by putting the arc center into the point-on-arc field. Preserve the reverse traversal of the original 21-segment path. | [Task guidance](tasks/task64_resume_zh.txt) |
| 68 | Five-segment path with rotation | Fix the false completion checks based on Idle, a zero count, and the 10-second grace branch. Release the buffer and restore the single-turn configuration after completion. | [Task guidance](tasks/task68_resume_zh.txt) |
| 80 | API buffer continuation triggered by remaining time | Set the first segment's deceleration to 1000. Check whether the status field named commandPos should be posCmd. Use the executed block count to help verify buffer completion. | [Task guidance](tasks/task80_resume_zh.txt) |
| 112 | First buffer segment, I/O event, and two-axis interpolation | v4 checks whether the buffer is drained, releases it after Halt, and reads back three axes and I/O. The v3 run failed. See the v4 status below. | [Task guidance](tasks/task112_resume_zh.txt) |
| 132 | Axis2 remaining time triggers Axis1 | Reuse the command constructor. Add a RemainingTime event for 1000 ms, suppress idle triggering, start Axis2 after enabling the event, and wait for both axes. | [Task guidance](tasks/task132_resume_zh.txt) |
| 140 | Remaining distance triggers negative absolute positioning | Use a controller event at 500 remaining distance on Axis3 to move Axis1 to −200. Document the implementation assumption for the source-axis speed, which the task leaves unspecified. | [Task guidance](tasks/task140_resume_zh.txt) |
| 199 | Falling edge on Output0.7 triggers relative motion on Axis8 | Fix the old I/O type and relocate the event options to their proper structure. Set the relative move to +120. Preserve the high and low levels and explicitly delete the event. | [Task guidance](tasks/task199_resume_zh.txt) |
| 201 | Falling edge on Output2.1 triggers relative motion on Axis10 | Specify the one-shot trigger and explicit deletion lifecycle. Verify deletion separately from a generic GetEventOption failure. | [Task guidance](tasks/task201_resume_zh.txt) |
| 202 | Falling edge on Output3.2 triggers relative motion on Axis11 | Fix the C++ type mismatch between std::string and const char*. Preserve the −180 relative move and shared completion deadline. | [Task guidance](tasks/task202_resume_zh.txt) |
| 231 | 36-segment path on Axis6, Axis7, and Axis4 | Verify which fields belong to AdvMotion::Profile and wmx3Api::Profile. Preserve the half-angle arc points and reverse-path generator. | [Task guidance](tasks/task231_resume_zh.txt) |
| 233 | 36-segment path on Axis8, Axis9, and Axis6 | Preserve the Rodrigues arc-point calculation and reversed segmentStarts targets. The 100 ms delay meets the minimum of 50 ms. Submit after the local checks. | [Task guidance](tasks/task233_resume_zh.txt) |
| 234 | 36-segment path on Axis9, Axis10, and Axis7 | Fix the Z formula for the arc points in segments 8 and 14. Generate the reverse path from forward segment starts to avoid the manual table's error in its second segment. | [Task guidance](tasks/task234_resume_zh.txt) |
| 283 | Event 1 from Axis2 to Axis1 | Starting from the empty template, configure Axis2 with 300 ms remaining to trigger Axis1 to absolute position 320. Enable the event before issuing the source move to 2700. | [Task guidance](tasks/task283_resume_zh.txt) |
| 284 | Event 2 from Axis3 to Axis2 | Starting from the empty template, configure 350 ms remaining to trigger the move to absolute position 340. Keep event ID 2, source axis 3, and action axis 2 distinct. | [Task guidance](tasks/task284_resume_zh.txt) |
| 285 | Event 3 from Axis4 to Axis3 | Use the identified RemainingTime and StartSinglePos APIs for the 400 ms trigger and absolute position 360. Implement the trigger in the controller event. | [Task guidance](tasks/task285_resume_zh.txt) |
| 286 | Event 4 from Axis5 to Axis4 | Remove singleShot and disableAfterActivate from startSinglePos. Keep the existing EventOption and wait for both axes. | [Task guidance](tasks/task286_resume_zh.txt) |
| 287 | Event 5 from Axis6 to Axis5 | Pass EventOption explicitly to SetEvent for the specified ID. Preserve the 500 ms trigger, target −400, and source-axis move to 3500. | [Task guidance](tasks/task287_resume_zh.txt) |
| 288 | Event 6 from Axis7 to Axis6 | The candidate only registers Axes{6,7}. Add the task entry point for the 550 ms trigger, target −420, and source-axis move to 3700. | [Task guidance](tasks/task288_resume_zh.txt) |

## Task 132 Example

The source currently contains `MakeTrapezoidalPosCommand` and its parameters, with an empty task body. Configure RemainingTime on Axis2 for 1000 ms and suppress idle triggering. The event output moves Axis1 to absolute position 500. Create and enable the event before starting Axis2 toward 2000. Confirm the event action and then wait for both axes to finish. The prompt explains that the event output structure differs from the standard `Motion::PosCommand` and requires the event-specific object.

## Task 234 Example

Correct the Z coordinate of the 45-degree arc points in segments 8 and 14. Generate the reverse path from the forward start points and segment types to replace the manual reverse table. The second reverse segment should start with a straight line. The saved candidate starts it with an arc, so returning to zero at the end leaves the path error unresolved.

## How to Use the Prompts

Each `tasks/task<ID>_resume_zh.txt` contains the engineering guidance for the corresponding agent. Provide it with the original task statement, current candidate code, and relevant session context. The task-specific prompt is sufficient without combining all five generic prompts. Its code names refer to the saved candidate, so verify that the working copy matches before resuming.

For tasks with existing code, the guidance identifies local fixes and structures to preserve. For tasks with an empty body, it specifies the API combinations and operation order. Tasks 32 and 233 focus on preserving the existing implementation and obtaining execution feedback because the review did not establish a defect. Task 64 has a mismatch between the task's arc center and the API's point-on-arc field. Task 140 leaves the source-axis speed unspecified. Both issues are documented in the prompts, and the task statements retain their original wording.

All 19 original sessions exhausted 24 steps and called wmx3_submit zero times. To resume a task, configure a new call budget in the runner and use a working copy of the original session. Prompt text alone cannot allocate extra steps. Log the outcome, cost, and prompt version of each recovery run separately from the original 24-step M2 score.

## Evidence and Validation Scope

- [Task-specific code anchors and API references](engineer_reviews.json) lists the functions, source locations, and review types.
- [Structured prompt index for all 19 tasks](task_hints.json).
- [Original session stopping states and tool counts](session_audit.json) retains the earlier findings and the original interruption-before-submission labels.
- [Content and reference checks](verification.json).

The design used public API documentation and candidate code. The reference solutions, ground truth, and test-task traces were outside this design review. The I/O capitalization guidance also drew on observed compilation errors from the training set. The API documentation is marked 3.6u1 and the run records use 3.7, so verify field ownership and type suggestions in a real build. The static review covers the prompts and their evidence.

A more process-oriented draft is stored in the [draft backup](../../../../archive/changes/m2_task_specific_guidance_20261022/before/). Five generic prompts remain available as optional references. [Resume after interruption](resume_after_budget_zh.txt) · [In-session reminder](nudge_during_task_zh.txt) · [Targeted retrieval](focus_retrieval_zh.txt) · [Complete the task body](finish_task_body_zh.txt) · [Resume after compaction](after_compaction_zh.txt). Use the 19 task-specific prompts in the table above as the primary entry points.

## Task 112 v3 and v4 Retest on 2026-10-23

The v3 run resumed a copy of the original session at step 24. It added 24 steps for a total of 48. Its only submission compiled. Execution confirmed that all 3 buffer blocks finished and Axis2 reached 150. FreeApiBuffer then returned 295, leaving the task incomplete. The agent spent 18 steps searching and reading, edited for 3 steps, and submitted at step 22 of the resumed run. The last two editing steps produced no further submission.

The v3 version corrected the completion check. Its guidance omitted the Halt call required before releasing the first segment, so the generated code called Free directly. The new FreeTaskBuffer helper also lacked a call site. The v4 prompt explicitly calls for Halt, followed by a bounded Free retry, and integrates the helper into cleanup for the first segment. Automatic review blocked up to three extra recovery steps. The user then chose to keep the current result, and the run ended with no further model or VM calls.

The two trials and their budgets were recorded separately. The original M2 baseline, the first 24+10=34-step recovery, the reference materials, and the original scores were retained. The unguided training index kept its previous entries. [v3 run record](../../recovery/task112_guidance_v3_20261023/README.md)

This guidance revision followed an examination of the training failure. The earlier diagnosis consulted reference materials, while the generating agent received neither the reference source code nor the ground-truth trajectories. The initial note about the scope of the reference review describes the 2026-10-22 prompt design stage. The v2 guidance and metadata are in the [backup](../../../../archive/changes/task112_guidance_v3_20261023/before/), and the complete v3 run is retained in the checkpoint.

## Full Replay with Task 112 v5 Guidance on 2026-10-23

A fresh copy of the original 24-step session resumed for 14 additional steps, reaching 38 steps and making three submissions. The final program compiled, executed, and passed strict scoring. DTW was 0 for all three axes and the scored output columns. The v5.1 prompt aligns the buffer size with the successful code at 3 MiB. The record retains the actual v5 input, the 34-step and 48-step branches, the three unused extra steps, and the unguided training index. The v5.1 parameter edit had no separate full replay. [v5 run record](../../recovery/task112_guidance_v5_20261023/README.md)
