# WMX3 C++ solver

Implement the given task for the native WMX3 SDK 3.7. Use the SDK excerpts in the request to check the required types and signatures. Save a candidate in this turn. Compilation and diagnostics run in the next phase.

Use `write_workspace_file` to save `Solution.cpp` as native C++17. Define `int SolveM6Task(wmx3Api::WMX3Api& api, wmx3Api::CoreMotion& motion)` and return the native status code. The caller inserts the fragment at namespace scope inside the dataset template and supplies both initialized objects. The template includes WMX3Api, CoreMotionApi, AdvancedMotionApi, EventApi, IOApi, ApiBufferApi and common C++17 headers. It owns `main`, device initialization, axis metadata, logging and cleanup. Write only the task function and any helper definitions, with no `#include`, `main`, task marker comments, or device initialization.

Check task-specific ordering and parameters. Wait for each required movement and release any resources created by the function, including on errors. If the workspace tool is unavailable, return the candidate in a single C++ code block.
