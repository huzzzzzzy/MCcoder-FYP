# M2 MCCoder experiment

Layout: definitions, configuration and prompts are in `experiment/baselines/harness_agent`; implementation is in `experiment/M2/implementation/mccoder`. Local resource links preserve relative-path compatibility.

English | [中文](README.zh.md)


Python entry points, bridges, experiment logic, and standalone utilities live in `mccoder/src/`.

The model sees exactly six native Harness tools: `grep`, `vector_search`, `read`, `write`, `edit`, and `wmx3_submit`. Retrieval and source reads are optional. A fresh task runs in one Harness Session and one Harness Turn as:

```text
Optional Grep/Vector search/Read -> Write/Edit -> wmx3_submit -> Python global FIFO -> WMX3
                                                ^                         |
                                                |-- repairable result ----|
```

One model Step may contain multiple Tool Calls. Harness accepts all of them and, with `maxParallelToolCalls: 1`, executes them serially in model-returned order; every call keeps its own Tool Call/Result ID pair.

`grep` and `vector_search` are optional retrieval methods; neither retrieval nor `read` is required before code modification or submission. `vector_search` accepts a non-empty `query`, an optional `collection` (`all`, `api_symbols`, `guides`, or `samples`), and an optional `top_k` from 1 to 8 with a default of 5. It embeds the query with `text-embedding-3-large`, merges the selected Chroma collections by cosine distance, and returns bounded excerpts plus paths and line offsets that can be passed to `read`.

Each task exposes `vector_search` through a separate authenticated loopback bridge. The bridge opens the published database lazily, validates its manifest, collection metadata, counts, embedding model, and source hashes, and caches a completed request by Tool Call ID so a lost HTTP response does not repeat the paid Embedding request. A missing database, incompatible manifest, changed source, or missing credentials for the provider recorded in the manifest becomes a native tool error; `grep` remains available for exact local retrieval.

`wmx3_submit` has no model-supplied code argument. As in M2, the TypeScript tool reads the real `Program.cpp`, then calls an authenticated per-task loopback bridge using its Tool Call ID as an idempotency key. Python independently reads the same regular UTF-8 file; those exact bytes are the only WMX3 input. It does not impose a fixed-template policy, require a prior model mutation, or require `wmx3_submit` to be the final Tool Call in a Step. Correctable build/run failures return as the native `ToolResultBlock`, so the Agent repairs and resubmits inside the same Turn. Success and terminal failures conclude the Turn after the Tool Result is durably recorded.

## Run

M2 uses the LLM provider routes centralized in `experiment/shared/userlib/llm_api.py`. Embeddings are centralized in `experiment/shared/userlib/embedding_api.py` and use the OpenAI-compatible route with `text-embedding-3-large`. The following official DeepSeek example runs from the v4 project root:

```bash
conda run -n test-2 --no-capture-output \
python -u eval_test.py \
--agent m2 \
--llm-provider deepseek \
--model-name deepseek-v4-flash \
--start-id 1 \
--end-id 2 \
--sample-size 0 \
--workers 1
```

M2 is not a versioned experiment, so do not pass `--experiment-version`.

Use `--max-steps N` to override `max_tool_rounds_per_candidate` from `config.json` for one M2 run. The CLI value takes precedence without rewriting the config file. With `--continue`, the value is the cumulative Session target: continuing a 24-Step Session with `--max-steps 48` permits at most 24 additional Steps.

New logs are written to:

```text
runs/baselines/harness_agent/default/{model}-M2/taskN/
```

The log root may also contain `*-M2-Harness` directories. They are retained evaluation records, and new M2 runs do not write to them. Each task keeps the uncompressed Harness Session JSONL, the host execution event log, `Program.cpp`, WMX3 artifacts, execution report, and terminal marker. `--resume` skips terminal tasks; an unfinished directory is cleared and rerun from the beginning.

`--continue` is the separate M2-only path for a failed Session whose latest Turn ended `blocked` at an earlier Step ceiling. It preserves the task directory, cold-resumes the same Harness Session ID, restores successful Grep or vector-search evidence and completed WMX3 failure records, and opens another Turn. Successful tasks and failures that are not safe continuations remain untouched. `max_tool_rounds_per_candidate` is the cumulative Session target: a 12-Step Session continued under a value of 24 receives at most 12 additional Steps.

```bash
conda run -n test-2 --no-capture-output \
python -u eval_test.py \
--agent m2 \
--llm-provider deepseek \
--model-name deepseek-v4-flash \
--sample-size 0 \
--workers 4 \
--continue
```

## Knowledge base

M2-M4 and M6-M8 use the same API Markdown, Guide Markdown, and C++ SampleCode snapshot. The SampleCode corpus includes the complete native WMX3 execution-log example. Runtime Grep remains local to each experiment, while vector search reads one shared published database. The CHM and other copied material are retained for provenance but are not searchable by the Agent.

## Build the vector database

`build_vector_database.py` writes one Chroma database with separate `api_symbols`, `guides`, and `samples` collections. An API or Guide Markdown file remains one complete document when its embedding input is at most 7,300 tokens; a longer file uses token-bounded windows whose adjacent parts overlap by 300 characters. This leaves headroom below the embedding endpoint's 8,191-token input limit. SampleCode uses the same structure-aware `load_sample_chunks` parser and `text-embedding-3-large` client as M1. The dry-run report lists every split file, its original token count, and the resulting part count before a paid build.

For a real build, set `COMPAT_API_KEY` and `COMPAT_BASE_URL`. Inspect all source counts and token warnings without calling the embedding API:

```bash
conda run -n agent-docs python \
experiment/M2/implementation/mccoder/src/build_vector_database.py \
--dry-run
```

Build and validate the database:

```bash
conda run -n agent-docs python \
experiment/M2/implementation/mccoder/src/build_vector_database.py
```

The default output is the shared `datasets/knowledge/wmx3/wmx3_knowledge/`. Its persisted identifiers are experiment-neutral: `wmx3_samples`, `wmx3_api_symbols`, `wmx3_guides`, `wmx3_vector_sources`, and `wmx3_vector_database_manifest`. M2-M4 and M6-M8 all read this path, so run only one experiment builder after a corpus or embedding change. A build uses a sibling staging directory and publishes only after all three collections and retrieval smoke queries succeed.

## Tests

```bash
cd experiment/M2/implementation/mccoder/runtime
../../deepseek-harness/node_modules/.bin/tsc --project tsconfig.json
../../deepseek-harness/node_modules/.bin/vitest run --config vitest.config.ts
```

```bash
conda run -n test-2 pytest -q experiment/M2/implementation/mccoder/test
```

The real JSON-RPC integration tests use a local mock DeepSeek-compatible SSE endpoint and start the actual M2 Node runtime. The live official-provider smoke tests is skipped unless `DEEPSEEK_API_KEY` is available.
