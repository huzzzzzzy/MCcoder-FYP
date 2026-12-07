/** Host-owned step, submission, and source state for the coding model. */
import { createHash } from 'node:crypto'
import { constants } from 'node:fs'
import { open, realpath } from 'node:fs/promises'
import { resolve } from 'node:path'
import type { Context } from '../../../../shared/deepseek_harness/M4/harness_agent/vendor/cordis/lib/types/index.js'
// @ts-expect-error The bundled runtime publishes declarations under lib/types.
import { createUserMessage as bundledCreateUserMessage } from '../../../../shared/deepseek_harness/M4/harness_agent/packages/llm/llm/lib/index.js'

const createUserMessage = bundledCreateUserMessage as typeof import('../../../../shared/deepseek_harness/M4/harness_agent/packages/llm/llm/lib/types/index.js').createUserMessage
const MAX_SOURCE_BYTES = 10 * 1024 * 1024
const SHA256 = /^[0-9a-f]{64}$/u

interface Progress {
  submissionsUsed: number
  submissionCountKnown: boolean
  successfulMutations: number
  lastSubmittedSha256: string | null
  terminal: boolean
}

function positiveEnvironment(name: string): number {
  const raw = process.env[name]?.trim()
  const value = raw ? Number(raw) : NaN
  if (!Number.isInteger(value) || value < 1) throw new Error(`${name} must be a positive integer`)
  return value
}

async function sourceSha256(path: string): Promise<string | null> {
  try {
    const handle = await open(path, constants.O_RDONLY | constants.O_NOFOLLOW)
    try {
      const info = await handle.stat()
      if (!info.isFile() || info.size > MAX_SOURCE_BYTES) return null
      return createHash('sha256').update(await handle.readFile()).digest('hex')
    } finally {
      await handle.close()
    }
  } catch {
    return null
  }
}

/** Install only on this variant; the common solver's limits remain authoritative. */
export async function installBudgetReminders(ctx: Context): Promise<void> {
  const workspaceRaw = process.env.M2_WORKSPACE_ROOT
  if (!workspaceRaw) throw new Error('M2_WORKSPACE_ROOT is required for budget state')
  const workspace = await realpath(workspaceRaw)
  const maxSteps = positiveEnvironment('M2_MAX_TOOL_STEPS')
  const maxSubmissions = positiveEnvironment('M4_MAX_WMX3_SUBMISSIONS')
  const templateSha256 = await sourceSha256(resolve(workspace, 'ProgramTemplate.cpp'))
  if (templateSha256 === null) throw new Error('Cannot verify the initial template for budget state')
  const states = new WeakMap<object, Progress>()
  const stateFor = (agent: object): Progress => {
    let state = states.get(agent)
    if (!state) {
      state = { submissionsUsed: 0, submissionCountKnown: true, successfulMutations: 0, lastSubmittedSha256: null, terminal: false }
      states.set(agent, state)
    }
    return state
  }

  // Observe canonical structured outcomes, not model-facing diagnostic prose.
  // In particular a rejected or duplicate request consumes no new candidate.
  ctx.on('tools/result', (exec, result) => {
    if (!exec.agent) return
    const state = stateFor(exec.agent)
    if ((exec.name === 'write' || exec.name === 'edit') && !result.isError) {
      state.successfulMutations += 1
    }
    if (exec.name !== 'wmx3_submit') return
    if (result.isError) {
      // A lost transport result cannot establish whether the host consumed a
      // candidate. Disclose uncertainty until a later canonical reply arrives.
      state.submissionCountKnown = false
      return
    }
    if (result.concludesTurn) state.terminal = true
    const value = result.value
    if (!value || typeof value !== 'object' || Array.isArray(value)) {
      state.submissionCountKnown = false
      return
    }
    const index = value.candidate_index
    if (value.schema_version !== 1 || value.attempt_id !== String(exec.callId)
      || typeof index !== 'number' || !Number.isInteger(index) || index < 0
      || !['success', 'repairable_failure', 'terminal_failure', 'rejected'].includes(String(value.status))) {
      state.submissionCountKnown = false
      return
    }
    const consumed = value.status !== 'rejected'
      && value.error_kind !== 'duplicate_code_candidate' && value.error_kind !== 'wmx3_bridge_internal'
    state.terminal ||= value.status === 'success' || value.status === 'terminal_failure'
    state.submissionsUsed = Math.max(state.submissionsUsed, index + (consumed ? 1 : 0))
    state.submissionCountKnown = true
    if (consumed && typeof value.code_sha256 === 'string' && SHA256.test(value.code_sha256)) {
      state.lastSubmittedSha256 = value.code_sha256
    }
  })

  ctx.on('agent/pre-step', async ({ agent, step }, next) => {
    const decision = await next()
    if (decision.kind !== 'enter') return decision
    if (step > maxSteps) return { kind: 'reject' }
    const state = stateFor(agent)
    // An injected message must not wake a turn that the WMX3 tool concluded.
    if (state.terminal) return decision
    const currentSha256 = await sourceSha256(resolve(workspace, 'Program.cpp'))
    const programState = currentSha256 === null ? 'unavailable'
      : currentSha256 !== templateSha256 ? 'modified'
        : state.successfulMutations > 0 ? 'matches_template' : 'unmodified'
    const usedSteps = step - 1
    const remainingSteps = Math.max(0, maxSteps - usedSteps)
    const changedSinceSubmission = currentSha256 !== null && state.lastSubmittedSha256 !== null
      ? currentSha256 !== state.lastSubmittedSha256 : null
    const budget = {
      schema_version: 1, next_step: step, used_steps: usedSteps,
      max_steps: maxSteps, remaining_steps: remainingSteps,
      submissions_used: state.submissionCountKnown ? state.submissionsUsed : null,
      max_submissions: maxSubmissions,
      remaining_submissions: state.submissionCountKnown ? Math.max(0, maxSubmissions - state.submissionsUsed) : null,
      program_state: programState, program_changed_since_last_submission: changedSinceSubmission,
    }
    const submissionText = state.submissionCountKnown
      ? `已提交 ${state.submissionsUsed}/${maxSubmissions} 次`
      : `提交次数暂不可确认（上限 ${maxSubmissions} 次），以宿主反馈为准`
    const programText = programState === 'unmodified' ? 'Program.cpp 尚未修改'
      : programState === 'matches_template' ? 'Program.cpp 已写入，当前与初始模板一致'
        : programState === 'unavailable' ? 'Program.cpp 状态暂不可读取'
          : changedSinceSubmission === false ? 'Program.cpp 已修改，当前内容与上次提交一致'
            : 'Program.cpp 已修改，当前版本尚未提交'
    const content = `<runtime-budget>\n${JSON.stringify(budget)}\n`
      + `已用 ${usedSteps} 步，剩余 ${remainingSteps} 步；${submissionText}；${programText}。\n`
      + 'Use this latest host state. Remaining steps include the upcoming step. '
      + 'Reserve steps for writing, submitting, and repair; restrict lookups to unresolved blocking facts.\n'
      + '</runtime-budget>'
    return {
      kind: 'enter',
      messages: [...decision.messages, createUserMessage({
        content: [{ type: 'text', text: content }],
        source: { kind: 'plugin', plugin: 'm4-budget' },
      })],
    }
  })
}
