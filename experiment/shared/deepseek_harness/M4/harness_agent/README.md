# MCCoder lite JSON-RPC runtime

This private runtime serves M2_lite or M4_lite through the Python SDK and runtime.ts. Model adapters, session JSONL, checkpoints, token metering, context compaction, local subprocesses and experiment tools are retained.

UI, website, CLI/ACP apps, profiles, skills, goals, jobs, shell tools and subagent execution have been removed. An existing experiment cordis.yml is required through DSH_CORDIS_CONFIG. Standard output is reserved for JSON-RPC; shutdown and signals dispose the runtime.

The compatible adapter retains its transitive dependencies for the existing Chat Completions and Responses protocols. Python evaluation and development tests live in the parent MCCoder project. Original licenses and third-party notices are retained.

The retained tsconfig.json source aliases are required at runtime, not optional UI/build metadata. Keep it with runtime.ts.
