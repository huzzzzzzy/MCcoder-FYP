# Second English Engineering Guidance Revision for Four Failed Training Tasks

This revision uses actual failures from the latest English-guided continuation to identify the current stopping points. The prompts are ready for injection and execution.

| Task | Latest observed issue | Focus of the revised guidance | English prompt |
| --- | --- | --- | --- |
| 49 | `StartPos` requires `TriggerEvents*`. The candidate passed `Trigger*`. | Specify how to construct `TriggerEvents` and `CompletedTime`. Keep the speed sequence and the controller-trigger wait. | [task49_resume_en.txt](tasks/task49_resume_en.txt) |
| 75 | The master finished with the slave still at 0. `StopECAM` returned 65568. | Remove wildcard types and the unconfigured fallback, verify the table configuration and actual slave following, and propagate stop errors. | [task75_resume_en.txt](tasks/task75_resume_en.txt) |
| 77 | Type and member probes repeatedly failed compilation. The task body remained disabled by `#if 0`. | Remove the probes, restore the complete Periodic workflow, and save and restore the actual single-turn settings. | [task77_resume_en.txt](tasks/task77_resume_en.txt) |
| 78 | Guessed arrays and 0/1 argument combinations returned 1585 and 1553. | Verify the configuration and initialization contract before starting Repeat, and retain both master moves. | [task78_resume_en.txt](tasks/task78_resume_en.txt) |

Compiler output from Task 49 confirms the type of the second `StartPos` argument. The guidance uses nested fields from the local API page. Those fields still need a live compilation check. Some API details and overload arguments for table configuration and initialization remain unconfirmed across the three E-CAM tasks. The revised prompts direct the solver to verify these details before choosing an API or assuming an array layout. Windows SDK checks remain pending.

The English prompts, sessions, code, errors, logs, scores, and training index used for the original 15 tasks were preserved. Earlier records identify the guidance used at the time. The unified index points to the new prompts for future runs of these four tasks. New execution results will determine whether the revisions succeed.

[Per-task sources, hashes, and error references](guidance_manifest.json) · [Static verification](verification.json) · [Unified English entry point](../ENGINEERING_GUIDANCE.md)
