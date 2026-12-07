# Tasks 75, 77, and 78 WMX3 3.7 Explicit-Interface Guidance v3

All three English prompts are ready for injection and continuation. This preparation involved zero model API calls and zero VM submissions.

| Task | Mode | Changes to the current candidate | English guidance |
| --- | --- | --- | --- |
| 75 | Normal | Replace legacy structure inference with explicit master and slave configuration. Reuse the existing master-axis motion and logging. | [task75_resume_en.txt](tasks/task75_resume_en.txt) |
| 77 | Periodic | Replace the branch that skips E-CAM and reports an error at the end. Retain saving and restoring the actual single-turn settings. | [task77_resume_en.txt](tasks/task77_resume_en.txt) |
| 78 | Repeat | Remove the legacy interface-availability check and unconditional error. Start E-CAM and restore the final master-axis move. | [task78_resume_en.txt](tasks/task78_resume_en.txt) |

Each prompt gives the exact settings for `ECAMMasterData`, `ECAMSlaveData`, `option`, `pos[]`, and `slave.masterChannel`, along with checks for `SetECAMMaster`, `SetECAMSlave`, and `StartECAM` in that order. For cleanup, wait 20 ms after `StopECAM` succeeds, then call `ClearECAMSlave` and `ClearECAMMaster` in order. Handle partial configuration failures and track resource ownership. Use the axis numbers, table coordinates, modes, speeds, acceleration, and deceleration specified in each task.

The guidance uses API information from the SDK 3.7 reference implementations and the independent passing diagnostics for all three modes on the current VM. It provides task-specific configuration examples and leaves the full reference program, reference trace, strict scoring feedback, and final slave-axis acceptance positions outside the prompts. Record future runs as continuations under this engineering guidance.

The current candidates and full sessions come from the latest `failed4_guided_v2` batch. The manifest records paths, hashes, cumulative steps, and cumulative submission counts. Earlier guidance, original sessions, generated code, run logs, scores, and the training source index were preserved. This revision changes the guidance entry point for future runs.

[Per-task sources and API evidence](guidance_manifest.json) · [Static verification](verification.json) · [Unified English entry point](../ENGINEERING_GUIDANCE.md)
