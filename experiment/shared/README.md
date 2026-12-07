# Shared Runtime Dependencies

- [userlib](userlib/) contains shared code for model access, WMX3 communication, trajectory evaluation, plotting, and SDK retrieval.
- [model_routes](model_routes/) contains model routing examples that omit credentials. Select a configuration with `--model-config`.
- The [shared SDK 3.7 vector index](vector_database/wmx3_knowledge_sdk37_r2/) supports retrieval in M2 and M3.
- [deepseek_harness](deepseek_harness/) contains the runtime source, build output, and lockfiles for M2, M3, and M4. Follow the [package setup instructions](../../README.md) to install the workspaces you need.
