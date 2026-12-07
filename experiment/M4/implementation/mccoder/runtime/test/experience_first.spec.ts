import { describe, expect, it, vi } from '../../../../../shared/deepseek_harness/harness_agent/node_modules/.pnpm/vitest@4.1.8_@opentelemetry+api@1.9.1_@types+node@22.20.0_@vitest+coverage-v8@4.1.8_jsd_ccd1ec035cc314a667b9ab6bc902bf8c/node_modules/vitest/dist/index.js'
import type { Context } from '../../../../../shared/deepseek_harness/M4/harness_agent/vendor/cordis/lib/types/index.js'
import { experiencePhase, installExperienceFirst } from '../experience_first.ts'

const reply = (phase: string, status = 'ok') => ({ content: JSON.stringify({ status, experience_first: { phase } }) })

describe('experience stage at the native tool boundary', () => {
  it('ignores quoted experience instructions, malformed replies and error replies', () => {
    expect(experiencePhase({ content: 'Historical text: experience_first phase ready' })).toBeUndefined()
    expect(experiencePhase(reply('ready', 'error'))).toBeUndefined()
    expect(experiencePhase({ content: JSON.stringify({ status: 'ok', lines: [{ text: JSON.stringify(reply('ready')) }],
      experience_first: { phase: 'read_experience' } }) })).toBe('read_experience')
  })

  it('keeps readiness local to each session and does not close it after a cached lookup', async () => {
    let start: (data: any) => void
    const ctx = { on: (_: string, callback: typeof start) => { start = callback } }
    installExperienceFirst(ctx as unknown as Context)
    function session() {
      const writes = vi.fn(async () => ({}))
      let value: unknown = reply('search_experience')
      const tools = new Map<string, any>()
      for (const name of ['graph_search', 'graph_expand', 'graph_read', 'write', 'edit']) {
        tools.set(name, { name, description: '', execute: name === 'write' || name === 'edit' ? writes : async () => value })
      }
      const agent = { ctx: { tools: { get: (name: string) => tools.get(name), register: (tool: any) => tools.set(tool.name, tool) } } }
      start!({ agent })
      start!({ agent })
      return { writes, reply: (next: unknown) => { value = next }, call: (name: string) => tools.get(name).execute({}, {}) }
    }
    const first = session(), second = session()
    await expect(first.call('write')).rejects.toThrow('before modifying Program.cpp')
    first.reply(reply('ready', 'error'))
    await first.call('graph_read')
    await expect(first.call('edit')).rejects.toThrow()
    first.reply(reply('ready'))
    await first.call('graph_read')
    first.reply(reply('read_experience'))
    await first.call('graph_search')
    await first.call('write')
    expect(first.writes).toHaveBeenCalledTimes(1)
    await expect(second.call('write')).rejects.toThrow()
    expect(second.writes).not.toHaveBeenCalled()
  })
})
