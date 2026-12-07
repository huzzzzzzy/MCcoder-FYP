import { mkdtemp, rm, writeFile } from 'node:fs/promises'
import { tmpdir } from 'node:os'
import { resolve } from 'node:path'
import { afterEach, beforeEach, describe, expect, it, vi } from '../../../../../shared/deepseek_harness/harness_agent/node_modules/.pnpm/vitest@4.1.8_@opentelemetry+api@1.9.1_@types+node@22.20.0_@vitest+coverage-v8@4.1.8_jsd_ccd1ec035cc314a667b9ab6bc902bf8c/node_modules/vitest/dist/index.js'
import type { Context } from '../../../../../shared/deepseek_harness/M4/harness_agent/vendor/cordis/lib/types/index.js'
import { installBudgetReminders } from '../budget_state.ts'

type Handler = (...args: any[]) => any
const template = '// initial template\n'
let workspace: string

beforeEach(async () => {
  workspace = await mkdtemp(resolve(tmpdir(), 'm4-budget-'))
  await writeFile(resolve(workspace, 'ProgramTemplate.cpp'), template)
  await writeFile(resolve(workspace, 'Program.cpp'), template)
  vi.stubEnv('M2_WORKSPACE_ROOT', workspace)
  vi.stubEnv('M2_MAX_TOOL_STEPS', '24')
  vi.stubEnv('M4_MAX_WMX3_SUBMISSIONS', '3')
})

afterEach(async () => {
  vi.unstubAllEnvs()
  await rm(workspace, { recursive: true, force: true })
})

async function fixture() {
  const handlers = new Map<string, Handler>()
  const ctx = { on: (name: string, handler: Handler) => { handlers.set(name, handler) } }
  await installBudgetReminders(ctx as unknown as Context)
  const agent = {}
  const observe = (name: string, value: unknown, callId = 'call', isError = false, concludesTurn = false) => {
    handlers.get('tools/result')!({ name, callId, agent }, { isError, value, content: [], ...(concludesTurn ? { concludesTurn: true } : {}) })
  }
  const step = async (number: number, decision: any = { kind: 'enter', messages: [] }) => {
    const result = await handlers.get('agent/pre-step')!({ agent, step: number }, async () => decision)
    if (result.kind !== 'enter' || result.messages.length === decision.messages.length) return { result }
    const message = result.messages.at(-1)
    const text = message.content[0].text as string
    const state = JSON.parse(text.split('\n')[1]!)
    return { result, text, state }
  }
  return { agent, observe, step }
}

function submission(status: string, index: number, errorKind: string | null = null) {
  return { schema_version: 1, attempt_id: 'call', status, candidate_index: index,
    error_kind: errorKind, code_sha256: 'a'.repeat(64) }
}

describe('host budget reminders', () => {
  it('preserves the task message and discloses the initial budget before step 1', async () => {
    const f = await fixture()
    const original = { content: [{ type: 'text', text: 'real task' }] }
    const { state, result } = await f.step(1, { kind: 'enter', messages: [original] })
    expect(result.messages[0]).toBe(original)
    expect(state).toMatchObject({ used_steps: 0, remaining_steps: 24,
      submissions_used: 0, max_submissions: 3, program_state: 'unmodified' })
    expect(result.messages[1].source).toEqual({ kind: 'plugin', plugin: 'm4-budget' })
  })

  it('produces the requested 18 used / 6 remaining example from actual coordinates', async () => {
    const f = await fixture()
    const { state, text } = await f.step(19)
    expect(state).toMatchObject({ next_step: 19, used_steps: 18, remaining_steps: 6 })
    expect(text).toContain('已用 18 步，剩余 6 步；已提交 0/3 次；Program.cpp 尚未修改。')
  })

  it('uses configured limits rather than assuming 24 steps and three submissions', async () => {
    vi.stubEnv('M2_MAX_TOOL_STEPS', '5')
    vi.stubEnv('M4_MAX_WMX3_SUBMISSIONS', '2')
    const f = await fixture()
    expect((await f.step(2)).state).toMatchObject({ max_steps: 5, used_steps: 1,
      remaining_steps: 4, max_submissions: 2, remaining_submissions: 2 })
  })

  it('counts a real failed candidate once even if its canonical result is observed again', async () => {
    const f = await fixture()
    await writeFile(resolve(workspace, 'Program.cpp'), '// changed code\n')
    f.observe('write', {})
    f.observe('wmx3_submit', submission('repairable_failure', 0, 'wmx3_build'))
    f.observe('wmx3_submit', submission('repairable_failure', 0, 'wmx3_build'))
    expect((await f.step(3)).state).toMatchObject({ submissions_used: 1, remaining_submissions: 2,
      program_state: 'modified', program_changed_since_last_submission: true })
  })

  it('does not count rejected preflight requests as device submissions', async () => {
    const f = await fixture()
    f.observe('wmx3_submit', submission('rejected', 0, 'workspace_diverged'))
    expect((await f.step(2)).state).toMatchObject({ submissions_used: 0, remaining_submissions: 3 })
  })

  it('discloses an unknown count after a lost tool result, then recovers from an authoritative reply', async () => {
    const f = await fixture()
    f.observe('wmx3_submit', undefined, 'lost', true)
    const unknown = await f.step(2)
    expect(unknown.state.submissions_used).toBeNull()
    expect(unknown.state.remaining_submissions).toBeNull()
    expect(unknown.text).toContain('提交次数暂不可确认')
    f.observe('wmx3_submit', submission('repairable_failure', 1, 'wmx3_build'))
    expect((await f.step(3)).state.submissions_used).toBe(2)
  })

  it('distinguishes an untouched template from a later write that matches the template', async () => {
    const f = await fixture()
    f.observe('write', {})
    const current = await f.step(2)
    expect(current.state.program_state).toBe('matches_template')
    expect(current.text).toContain('当前与初始模板一致')
    expect(current.text).not.toContain('尚未修改')
  })

  it('keeps rejection and the hard step limit intact', async () => {
    const f = await fixture()
    expect((await f.step(25)).result).toEqual({ kind: 'reject' })
    expect((await f.step(2, { kind: 'reject' })).result).toEqual({ kind: 'reject' })
  })

  it.each(['success', 'terminal_failure'])('does not wake the turn after %s', async (status) => {
    const f = await fixture()
    f.observe('wmx3_submit', submission(status, 0))
    const decision = { kind: 'enter', messages: [] }
    expect((await f.step(2, decision)).result).toBe(decision)
  })

  it('preserves the canonical turn conclusion even when budget metadata is incomplete', async () => {
    const f = await fixture()
    f.observe('wmx3_submit', { schema_version: 1, attempt_id: 'call', status: 'success' }, 'call', false, true)
    const decision = { kind: 'enter', messages: [] }
    expect((await f.step(2, decision)).result).toBe(decision)
  })
})
