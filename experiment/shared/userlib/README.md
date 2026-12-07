# Shared Code and Templates

This directory contains code shared by M1–M5. Import a module as `experiment.shared.userlib.<module_name>`.

| Files | Purpose |
| --- | --- |
| `llm_api.py`, `llm_registry.py`, `llm_connection.py`, `llm_calls.py` | Model configuration, clients, connections, and call records |
| `embedding_api.py` | Client for the compatible embedding API |
| `wmx3_vector_sources.py` | SDK corpus parsing and static index paths |
| `vector_search_bridge.py`, `vector_search_tool.ts` | Python retrieval service and TypeScript tool registration |
| `eval_progress.py`, `eval_retrieval_logging.py` | Progress and retrieval logs |
| `eval_wmx3_pipeline.py`, `mceval_metrics.py`, `plot_log.py` | Execution evaluation, trajectory metrics, and plotting |
| `wmx3_local_vm.py`, `wmx3_code_sender.py`, `wmx3_cpp_receiver.py` | Windows VM connectivity, code submission, and reception |
| `WMX3Initialization.cpp` | Shared C++ template for initialization, logging, and cleanup |

From the package root, run `python -m experiment.shared.userlib.wmx3_cpp_receiver` to start the Windows receiver. The package also includes a standalone receiver and setup instructions. [Windows VM setup](../../../WMX3_Communication/README.md)

By default, the receiver monitors `WMX3Engine.exe` under the configured `--wmx3-root` and explicitly preserves the engine's high-resolution timer requests. This prevents the Windows 11 default policy from stretching the simulation interval from about 1 ms to about 16 ms. The monitor checks the process and policy every 0.2 seconds and reapplies the policy after an engine restart. The receiver also checks synchronously before and after each task and records the results in the response field `engine_timer_policy`. If applying or verifying the policy fails, the receiver blocks task execution and returns an error. When the engine is absent, it reports `waiting_for_engine` and waits for a new process. The policy preserves the other process power-throttling flags, the task program, and the WMX3 communication cycle setting.

Use `--no-engine-timer-policy` to disable monitoring for diagnostics. The policy already applied to a running engine stays in effect. The default monitor starts with the receiver and requires no separate startup service. VM scheduling can still introduce jitter around 1 ms. Use actual run logs to check the timing. The main project records deployment and measurements in `run_results/environment_checks/wmx3/timing_investigation_20261101/DEPLOYMENT.md`.

The [static vector index](../vector_database) is shared. M4 saves online experience under `_online_memory/` in its run directory. Package-root and `.env` resolution are independent of this module's location. [M4 run instructions](../../M4/README.md)

[Shared runtime dependencies](../README.md) · [FYP run package](../../../README.md)
