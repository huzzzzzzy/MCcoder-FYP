# Using the WMX3 functional knowledge tools

Use `graph_search`, `graph_expand` and `graph_read`. Search results are navigation previews; read the relevant source before relying on its API facts.

1. Search by the task's function, a known API name, or a specific missing fact. `kind=topic` finds functions; `kind=api`, `type`, `guide`, or `sample` narrows the resource type.
2. If the implementation flow is unfamiliar, read a programming guide. Follow its API links to inspect declarations and parameters. A known API can be queried directly.
3. Expand `CONTAINS` edges from a function to inspect its guides, APIs, types and examples together. `CALLS_API`, `USES_TYPE` and `MEMBER_OF` link related resources. Continue with `next_offset` for additional edges.
4. Use `graph_read` with a returned `kb:` node ID. Continue with `next_offset` when `has_more` is true. Returned locations refer to the original SDK documents or sample collection; the package also carries exact source copies.
5. Treat examples as reference code. Most are snippets; adapt axes, units, motion mode and task constraints. Documentation, source links and lexical API references do not certify a solution's build, runtime or task correctness.

Keyword search, graph expansion and source reads are fully local. Semantic/hybrid search reuses existing document vectors and embeds only the query. A semantic failure can be retried with `mode=keyword`.

This package contains static SDK knowledge. In M4, historical experiences and trajectories remain in the existing task-isolated experience graph. The functional package does not publish, edit or approve experiences.
