/** Keep implementation behind the task host's completed experience stage. */
import type { Context } from '../../../../shared/deepseek_harness/M4/harness_agent/vendor/cordis/lib/types/index.js'

export function experiencePhase(value: unknown): string | undefined {
  if (!value || typeof value !== 'object' || !('content' in value) || typeof value.content !== 'string') return
  try {
    const content = JSON.parse(value.content)
    if (content.status === 'ok' && typeof content.experience_first?.phase === 'string') {
      return content.experience_first.phase
    }
  } catch { /* Unstructured results cannot open the gate. */ }
}

export function installExperienceFirst(ctx: Context): void {
  const configured = new WeakSet<object>()
  ctx.on('agent/session-start', ({ agent }) => {
    if (configured.has(agent)) return
    let ready = false
    for (const name of ['graph_search', 'graph_read', 'graph_expand', 'write', 'edit'] as const) {
      const original = agent.ctx.tools.get(name)
      if (!original) throw new Error(`M4 requires tool ${name}`)
      agent.ctx.tools.register({
        ...original,
        description: name === 'graph_search'
          ? original.description + ' M4: first use kind=experience; read a candidate before API/document queries.'
          : name === 'graph_read'
            ? original.description + ' Experience nodes return summary, retained steps and decoded code with normal line pagination.'
            : original.description,
        async execute(args, exec) {
          if ((name === 'write' || name === 'edit') && !ready) {
            throw new Error('M4: first search experiences and read useful candidate content (or complete a verified empty search) before modifying Program.cpp.')
          }
          const value = await original.execute(args, exec)
          // Only host-produced structured state opens the gate. Never regress
          // after a later cached search or treat quoted historical text as state.
          if (name.startsWith('graph_') && experiencePhase(value) === 'ready') ready = true
          return value
        },
      })
    }
    // wmx3_submit is independently gated by the Python submission bridge. A
    // premature call returns canonical status=rejected without consuming a VM attempt.
    configured.add(agent)
  })
}
