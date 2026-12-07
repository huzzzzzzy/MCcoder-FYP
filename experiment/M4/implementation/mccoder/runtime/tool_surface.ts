/** One knowledge surface, with filesystem reads confined to the live program. */
import type { Context } from '../../../../shared/deepseek_harness/M4/harness_agent/vendor/cordis/lib/types/index.js'

export const GRAPH_AGENT_TOOLS = ['graph_search', 'graph_expand', 'graph_read', 'read', 'write', 'edit', 'wmx3_submit'] as const

export function installGraphToolSurface(ctx: Context): void {
  const originalRead = ctx.tools.get('read')
  if (!originalRead) throw new Error('The workspace read tool is required')
  const configured = new WeakSet<object>()
  ctx.on('agent/session-start', ({ agent }) => {
    if (configured.has(agent)) return
    agent.ctx.tools.restrict({ allow: GRAPH_AGENT_TOOLS })
    agent.ctx.tools.register({
      ...originalRead,
      description: 'Read a bounded line window of the current Program.cpp or read-only ProgramTemplate.cpp. Retrieve knowledge, documentation and examples through graph tools.',
      parameters: {
        type: 'object', additionalProperties: false,
        properties: {
          file_path: { type: 'string', enum: ['Program.cpp', 'ProgramTemplate.cpp'] },
          offset: { type: 'integer', minimum: 1 },
          limit: { type: 'integer', minimum: 1, maximum: 2000 },
        },
        required: ['file_path'],
      },
      async execute(args, exec) {
        if (!args || typeof args !== 'object' || Array.isArray(args)
          || !['Program.cpp', 'ProgramTemplate.cpp'].includes(String((args as Record<string, unknown>).file_path))) {
          throw new Error('read is limited to Program.cpp and ProgramTemplate.cpp; use graph_read for knowledge sources')
        }
        return originalRead.execute(args, exec)
      },
    })
    configured.add(agent)
  })
}
