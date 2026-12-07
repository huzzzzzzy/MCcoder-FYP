# WMX3 Functional Knowledge Base

[Open the graph](index.html). This directory now contains the readable graph, queryable knowledge storage, exact source copies and reused vectors. The graph is organized by function; guides, APIs, types and examples remain distinct resources inside each function.

| Content | Count |
|---|---:|
| Functions | 22 |
| API/type reference pages | 1,459 |
| Programming-guide pages | 447 |
| C++ examples | 158 |
| Graph nodes / edges | 2,087 / 4,449 |
| Reused vector records | 2,074 × 3,072 dimensions |

The existing `text-embedding-3-large` vectors are reused. Building this package makes **zero document-embedding requests**. Keyword search, traversal and reading make no model requests. Semantic queries require one query embedding on the first uncached query.

## Contents

```text
index.html                 Offline interactive graph
manifest.json              Active immutable data revision and file hashes
validation.json            Local source/storage integrity report
knowledge_base.py          Python search / expand / read API
cli.py                     Command-line interface
mcp_server.py              Stdio MCP server; no separate server installation
tools.json                 Native tool input schemas
AGENT_GUIDE.md             Retrieval guidance for an Agent
enable_m4.sh               Opt-in environment setting for the existing M4 runner
mcp_config.example.json    Ready local MCP configuration example
codex-mcp.example.toml     Equivalent Codex MCP configuration example
vectors/                   Reused NumPy embeddings and source-to-node mappings
revisions/<snapshot>/      graph.sqlite3, graph.json and exact sources/
build.py                   Reproducible local package builder
```

The vector rows are 1,461 API/type chunks, 447 guide chunks and 166 original sample chunks. These counts describe chunks, not source-file counts. The 33 examples extracted from guides are mapped to their existing guide vectors; original collection examples use the corresponding sample vectors. Reference-only collection entries map to functions. No extra example or function vectors are silently fabricated.

## Query locally

From the project root:

```bash
conda activate test-2
python docs/wmx3_knowledge_graph/cli.py validate
python docs/wmx3_knowledge_graph/cli.py search "StartPos" --kind api
python docs/wmx3_knowledge_graph/cli.py search "motion control" --kind topic
python docs/wmx3_knowledge_graph/cli.py expand "kb:topic:motion" --relation CONTAINS --direction out --limit 8
python docs/wmx3_knowledge_graph/cli.py read "kb:document:api/Motion/StartPos.md" --limit 80
python docs/wmx3_knowledge_graph/cli.py read "kb:example:2" --limit 80
```

`expand` returns `next_offset` when more neighbors remain; pass that value as `--offset`. Source reads use 1-based line offsets and return `next_offset` for subsequent windows. Each source read verifies the packaged content and its original container hash.

For semantic search with the existing project embedding configuration:

```bash
python docs/wmx3_knowledge_graph/cli.py search "absolute positioning with a motion profile" --kind api --function motion --mode semantic
```

No credentials are copied into this package. Inside MCCoder, the existing embedding client/configuration is reused. Outside the workspace, provide `COMPAT_API_KEY` and optionally `COMPAT_BASE_URL`, or inject an embedding backend in Python. NumPy is required only for vector queries.

## Agent connection

The package exposes `graph_search`, `graph_expand`, and `graph_read` through [tools.json](tools.json). Connect a compatible MCP client using [mcp_config.example.json](mcp_config.example.json), or adapt [codex-mcp.example.toml](codex-mcp.example.toml). The stdio server starts with:

```bash
conda run --no-capture-output -n test-2 python docs/wmx3_knowledge_graph/mcp_server.py
```

MCP clients exchange JSON-RPC on stdin/stdout. No model call occurs at startup. The server supports tool discovery and invocation; it is read-only.

Python callers can instantiate `KnowledgeBase` from `knowledge_base.py` and invoke `search`, `expand`, `read`, or `call`. `search_vector` accepts an already available query vector without invoking an embedding endpoint.

## M4 connection

M4 uses this directory as its default static knowledge source. A new run copies the active revision, reused vectors and reading tools to its method/model result directory as `_knowledge_base/`. Further tasks and resumed sessions reuse that private snapshot; updating this central package does not overwrite existing run copies.

The environment override is optional:

```bash
source docs/wmx3_knowledge_graph/enable_m4.sh
```

This sets `M4_FUNCTION_KB` explicitly to this directory. No experiment is launched by sourcing this file. An explicit empty override is reserved for isolated local fixtures.

When enabled:

- `graph_search(kind=topic, mode=keyword)` searches the 22 functions locally.
- API/document search results can include function node IDs.
- `graph_expand` and `graph_read` accept returned `kb:` IDs, with source locations preserved for submission notes and later evidence review.
- The knowledge snapshot and runtime hashes enter the task identity. A continuation cannot silently switch packages.
- Source reads must match both the packaged snapshot and M4's active SDK documents.

Existing M4 experience nodes remain available in the sibling `_online_memory/` store, with raw trajectories, code and verdicts under `taskN/`. This central package holds no learned experiences, task answers or acceptance results. From-zero source collection still initializes zero experience; normal runs retain their explicitly chosen initial memory. M1, M2 and M3 are unchanged. The previous mixed graph is [archived](../../archive/m4_graph_sdk37_r2_retired_20261116/README.md); see the [run isolation protocol](../../docs/decisions/2026-11-16-m4-functional-knowledge-default.md).

## Rebuild and verify

For document parsing/building, use `agent-docs`:

```bash
conda activate agent-docs
python tools/documentation/render_wmx3_examples_html.py
python docs/wmx3_knowledge_graph/build.py --refresh-graph
```

This reuses the published vectors. `--refresh-vectors` takes a fresh export of the existing shared Chroma index using a disposable copy; it does not re-embed documents or modify the original index. If source content changes, refresh the project's shared vectors first. A source/hash mismatch blocks publication rather than attaching old vectors to incompatible text.

The HTML remains an offline snapshot. Rebuild after data changes. The SQLite/JSON graph and source/vector files are the Agent-readable backend; the HTML itself is not embedded.

Functional placement is curated navigation metadata based on original TOC paths, API owners and explicit source references. Code/API edges are lexical references with evidence locations, not runtime validation. Always use source content and actual compilation/execution to assess correctness.

The old `../wmx3_cpp_examples/graph.html` URL redirects to this graph.

## Live coding trajectories in a run copy

M4 run copies write `_knowledge_base/trajectory/graph.sqlite3` during execution through native Harness event callbacks. One coding Step is one main node; tool calls and observations are child nodes, and `NEXT` links successive Steps. Each event transaction commits before the callback returns, so committed nodes remain available if a task is interrupted. The static revision remains frozen; post-task learning still requires independent review before experience publication. This central source directory does not receive experiment trajectories.
