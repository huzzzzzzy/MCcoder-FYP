/** MCCoder services only; deployment owns providers, persistence and tools. */
import type { Context } from '@deepseek-ai/cordis'
import Timer from '@deepseek-ai/cordis-plugin-timer'
import z from '@deepseek-ai/schemastery'
import Llm from '@deepseek-ai/dsh-llm'
import Session from '@deepseek-ai/dsh-session'
import SystemPrompt from '@deepseek-ai/dsh-system-prompt'
import Tools from '@deepseek-ai/dsh-tools'
import Agents from '@deepseek-ai/dsh-agent'
import Loop from '@deepseek-ai/dsh-agent-loop'
import Invariants from '@deepseek-ai/dsh-invariants'
import * as sessionInvariant from '@deepseek-ai/dsh-session/invariant'
import * as agentInvariant from '@deepseek-ai/dsh-agent/invariant'
import * as scopeInvariant from '@deepseek-ai/dsh-scope/invariant'
import * as loopInvariant from '@deepseek-ai/dsh-agent-loop/invariant'
import * as retry from '@deepseek-ai/dsh-llm-retry'

export const name = 'mccoder-spine'
export const Config = z.intersect([Loop.Config, SystemPrompt.Config,
  z.object({ tools: Tools.Config, invariants: Invariants.Config })])
export function apply(ctx: Context, config: any): void {
  ctx.plugin(Timer)
  ctx.plugin(Llm)
  ctx.plugin(Session)
  ctx.plugin(SystemPrompt, {
    includeHarnessIdentity: config.includeHarnessIdentity ?? true,
    includeRuntimeContext: config.includeRuntimeContext ?? true,
    persona: config.persona ?? '',
    ...(config.toolOrder !== undefined ? { toolOrder: config.toolOrder } : {}),
  })
  ctx.plugin(Tools, config.tools ?? {})
  ctx.plugin(Agents)
  ctx.plugin(retry)
  ctx.plugin(Invariants, config.invariants ?? {})
  ctx.plugin(sessionInvariant)
  ctx.plugin(agentInvariant)
  ctx.plugin(scopeInvariant)
  ctx.plugin(loopInvariant)
  ctx.plugin(Loop, { agents: config.agents ?? [],
    ...(config.maxParallelToolCalls !== undefined ? { maxParallelToolCalls: config.maxParallelToolCalls } : {}) })
}
