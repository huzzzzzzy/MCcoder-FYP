/** M4 exposes graph knowledge and workspace tools on the common coding loop. */
import { apply as applyM2 } from './base_m2_plugin.ts'
import { installBudgetReminders } from './budget_state.ts'
import { installGraphToolSurface } from './tool_surface.ts'
import { installExperienceFirst } from './experience_first.ts'
import type { Context } from '../../../../shared/deepseek_harness/M4/harness_agent/vendor/cordis/lib/types/index.js'
import type { ParameterSchemaSpec } from '../../../../shared/deepseek_harness/M4/harness_agent/packages/core/tools/lib/types/index.js'
// @ts-expect-error The common runtime publishes declarations in lib/types.
import { defineTool as bundledDefineTool } from '../../../../shared/deepseek_harness/M4/harness_agent/packages/core/tools/lib/index.js'

const defineTool = bundledDefineTool as typeof import('../../../../shared/deepseek_harness/M4/harness_agent/packages/core/tools/lib/types/index.js').defineTool
export const name = 'm4-tools'
export const inject = ['tools', 'subprocess']

export async function apply(ctx: Context): Promise<void> {
  await applyM2(ctx)
  const submit = ctx.tools.get('wmx3_submit')
  if (!submit) throw new Error('The WMX3 submission tool is required')
  ctx.on('agent/session-start', ({ agent }) => {
    agent.ctx.tools.register({
      ...submit,
      description: 'Submit the exact current Program.cpp bytes for WMX3 compilation, execution and M4 independent task acceptance. A repairable build, run or acceptance failure returns diagnostics for repair in this same Turn and shares the original submission budget. Success requires passing independent acceptance; terminal failure ends the task.',
    })
  })
  await installBudgetReminders(ctx)
  const endpoint = process.env.M4_GRAPH_TOOL_URL
  if (!endpoint) return // Explicit fixed_start control.
  const url = new URL(endpoint)
  if (url.protocol !== 'http:' || url.hostname !== '127.0.0.1' || !url.port
    || url.pathname !== '/v1/graph/tool' || url.username || url.password || url.search || url.hash) {
    throw new Error('M4 graph tool URL must use the task-local loopback bridge')
  }
  const token = process.env.M4_GRAPH_TOOL_TOKEN
  const snapshot = process.env.M4_GRAPH_SNAPSHOT_SHA256
  if (!token || !snapshot) throw new Error('M4 graph tools require a task token and pinned snapshot')
  const specs: Array<{ name: string; description: string; parameters: ParameterSchemaSpec }> = [
    {
      name: 'graph_search',
      description: 'Search graph knowledge for experiences, exact APIs and types, guides, SDK samples, or trajectories. API/type results may list up to two related_experiences with ids and conditions; choose whether to graph_read or graph_expand them. Semantic retrieval and keywords are combined for experiences and documents. Use mode=keyword for exact names or a local fallback. Check applicability before reuse.',
      parameters: {
        query: { type: 'string', required: true, description: 'Focused query, at most 2000 characters.' },
        kind: { type: 'string', description: 'all (default), experience, api, type, document, guide, sample, or trajectory.' },
        mode: { type: 'string', description: 'hybrid (default), keyword, or semantic. Keyword mode makes no embedding request.' },
        limit: { type: 'integer', description: 'Maximum results, 1..5, default 5.' },
      },
    },
    {
      name: 'graph_expand',
      description: 'Explore one hop from a graph node to connected experiences, APIs, documents, trajectory steps, observations, or code. Repeat for further hops.',
      parameters: {
        node_id: { type: 'string', required: true, description: 'An exact graph node ID.' },
        relation: { type: 'string', description: 'Optional exact relation, e.g. DERIVED_FROM, HAS_STEP, OBSERVED, USES_API, REUSES_CODE.' },
        limit: { type: 'integer', description: 'Maximum edges, 1..40, default 20.' },
      },
    },
    {
      name: 'graph_read',
      description: 'Read source content for a graph node. Historical trajectories may include failures. Continue at next_offset when has_more is true.',
      parameters: {
        node_id: { type: 'string', required: true, description: 'An exact graph node ID.' },
        offset: { type: 'integer', description: '1-based starting line, default 1.' },
        limit: { type: 'integer', description: 'Maximum lines, 1..120, default 80.' },
      },
    },
  ]
  for (const spec of specs) {
    ctx.tools.register(defineTool({
      ...spec,
      output: {
        schema: { type: 'object', additionalProperties: true },
        render: (_args, value) => [{ type: 'text', text: String(value.content) }],
      },
      async execute(args, exec) {
        const response = await fetch(endpoint, {
          method: 'POST', redirect: 'error',
          headers: { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json' },
          body: JSON.stringify({ schema_version: 1, request_id: exec.callId, tool: spec.name, arguments: args }),
          signal: AbortSignal.any([exec.signal, AbortSignal.timeout(75000)]),
        })
        if (!response.ok) throw new Error(`Graph bridge returned HTTP ${response.status}`)
        const raw = await response.text()
        if (Buffer.byteLength(raw) > 65000) throw new Error('Graph bridge response exceeds its bound')
        const value = JSON.parse(raw)
        if (value.schema_version !== 1 || value.request_id !== exec.callId || value.tool !== spec.name
          || value.snapshot_sha256 !== snapshot || !['ok', 'error'].includes(value.status)
          || typeof value.content !== 'string') {
          throw new Error('Graph bridge returned an invalid or unpinned response')
        }
        if (value.status === 'error') throw new Error(value.content)
        return value
      },
    }))
  }
  installGraphToolSurface(ctx)
  installExperienceFirst(ctx)
}
