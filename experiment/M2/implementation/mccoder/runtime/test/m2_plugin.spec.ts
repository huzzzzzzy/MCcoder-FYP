import { createHash } from 'node:crypto'
import { existsSync } from 'node:fs'
import { mkdtemp, mkdir, readFile, readdir, realpath, rm, symlink, writeFile } from 'node:fs/promises'
import { tmpdir } from 'node:os'
import { resolve } from 'node:path'
import { afterEach, beforeEach, describe, expect, it, vi } from '../../../../../shared/deepseek_harness/harness_agent/node_modules/.pnpm/vitest@4.1.8_@opentelemetry+api@1.9.1_@types+node@22.20.0_@vitest+coverage-v8@4.1.8_jsd_ccd1ec035cc314a667b9ab6bc902bf8c/node_modules/vitest/dist/index.js'
import type { Context } from '../../../../../shared/deepseek_harness/M2/harness_agent/vendor/cordis/lib/types/index.js'
import type {
  ToolDefinition,
  ToolRunContext,
} from '../../../../../shared/deepseek_harness/M2/harness_agent/packages/core/tools/lib/types/index.js'
import { apply } from '../m2_plugin.ts'

type EventHandler = (...args: any[]) => any

interface FakeAgent {
  session: {
    header: { cwd: string }
    events: any[]
  }
  steer: ReturnType<typeof vi.fn>
  concludeTurn: ReturnType<typeof vi.fn>
}

interface Fixture {
  root: string
  workspace: string
  docs: string
  templatePath: string
  template: string
  tools: Map<string, ToolDefinition>
  handlers: Map<string, EventHandler[]>
  spawn: ReturnType<typeof vi.fn>
  setRipgrep(stdout: string, exitCode?: number): void
  agent(): FakeAgent
  execute(name: string, args: unknown, agent: FakeAgent, callId?: string): Promise<any>
}

function replaceRegion(template: string, name: string, content: string): string {
  const pattern = new RegExp(
    `^([ \\t]*)// <${name}>\\s*$\\n[\\s\\S]*?^\\1// </${name}>\\s*$`,
    'gm',
  )
  const match = pattern.exec(template)
  if (match === null) throw new Error(`missing ${name}`)
  const indent = match[1] ?? ''
  return template.replace(
    pattern,
    `${indent}// <${name}>\n${content}\n${indent}// </${name}>`,
  )
}

function validProgram(template: string, body = '    std::cout << "task\\n";'): string {
  return replaceRegion(template, 'TASK_BODY', body).replace(/\s+$/u, '') + '\n'
}

function rgMatch(path: string, lineNumber: number, line: string): string {
  return JSON.stringify({
    type: 'match',
    data: {
      path: { text: path },
      lines: { text: `${line}\n` },
      line_number: lineNumber,
      absolute_offset: 0,
      submatches: [],
    },
  })
}

async function buildFixture(): Promise<Fixture> {
  const root = await mkdtemp(resolve(tmpdir(), 'm2-plugin-'))
  const workspace = resolve(root, 'workspace')
  const docs = resolve(root, 'docs')
  const templatePath = resolve(workspace, 'ProgramTemplate.cpp')
  await mkdir(workspace, { recursive: true })
  await mkdir(resolve(docs, 'wmx3_kb/grep_docs/api'), { recursive: true })
  await mkdir(resolve(docs, 'wmx3_kb/grep_docs/guide'), { recursive: true })
  await mkdir(resolve(docs, 'SampleCode'), { recursive: true })
  let projectRoot = await realpath(process.cwd())
  while (!existsSync(resolve(projectRoot, 'eval_test.py')) || !existsSync(resolve(projectRoot, 'experiment/shared'))) {
    const parent = resolve(projectRoot, '..')
    if (parent === projectRoot) throw new Error('Cannot locate the MCCoder project root')
    projectRoot = parent
  }
  const repositoryTemplate = resolve(projectRoot, 'experiment/shared/userlib/WMX3Initialization.cpp')
  const template = await readFile(repositoryTemplate, 'utf8')
  await writeFile(templatePath, template, 'utf8')
  await writeFile(resolve(workspace, 'Program.cpp'), template, 'utf8')
  await writeFile(resolve(docs, 'wmx3_kb/grep_docs/api/Test.md'), 'alpha\nbeta\ngamma\n', 'utf8')
  await writeFile(resolve(docs, 'wmx3_kb/grep_docs/guide/Guide.md'), 'guide\n', 'utf8')
  await writeFile(resolve(docs, 'SampleCode/WMX3API_MCEval_Samplecodes_cpp.txt'), 'sample\n', 'utf8')

  process.env.M2_WORKSPACE_ROOT = workspace
  process.env.M2_DOC_ROOT = docs
  process.env.M2_MAX_TOOL_STEPS = '12'
  process.env.M2_VECTOR_SEARCH_URL = 'http://127.0.0.1:38124/v1/vector/search'
  process.env.M2_VECTOR_SEARCH_TOKEN = 'test-vector-token'
  process.env.M2_WMX3_BRIDGE_URL = 'http://127.0.0.1:38123/v1/wmx3/submit'
  process.env.M2_WMX3_BRIDGE_TOKEN = 'test-bridge-token'

  const tools = new Map<string, ToolDefinition>()
  const handlers = new Map<string, EventHandler[]>()
  let ripgrepStdout = ''
  let ripgrepExitCode = 1
  const spawn = vi.fn((_spec: unknown) => {
    const stream = (text: string) => ({
      readFrom: (_offset: number) => ({ text, lossy: false }),
    })
    return {
      done: Promise.resolve({ exitCode: ripgrepExitCode, signal: null }),
      collected: {
        stdout: stream(ripgrepStdout),
        stderr: stream(''),
      },
    }
  })
  const ctx = {
    tools: {
      register(definition: ToolDefinition) {
        tools.set(definition.name, definition)
        return () => tools.delete(definition.name)
      },
    },
    subprocess: { spawn },
    on(event: string, handler: EventHandler) {
      const current = handlers.get(event) ?? []
      current.push(handler)
      handlers.set(event, current)
      return () => undefined
    },
  } as unknown as Context
  await apply(ctx)

  return {
    root,
    workspace,
    docs,
    templatePath,
    template,
    tools,
    handlers,
    spawn,
    setRipgrep(stdout: string, exitCode = stdout.length === 0 ? 1 : 0) {
      ripgrepStdout = stdout
      ripgrepExitCode = exitCode
    },
    agent() {
      return {
        session: { header: { cwd: workspace }, events: [] },
        steer: vi.fn(),
        concludeTurn: vi.fn(),
      }
    },
    async execute(name: string, args: unknown, agent: FakeAgent, callId = `call-${name}`): Promise<any> {
      const definition = tools.get(name)
      if (definition === undefined) throw new Error(`missing tool ${name}`)
      const exec = {
        callId,
        name,
        arguments: args,
        signal: new AbortController().signal,
        agent,
        concludeTurn: agent.concludeTurn,
      } as unknown as ToolRunContext
      return definition.execute(args, exec)
    },
  }
}

describe.sequential('M2 Cordis tool plugin', () => {
  let fixture: Fixture

  beforeEach(async () => {
    fixture = await buildFixture()
  })

  afterEach(async () => {
    await rm(fixture.root, { recursive: true, force: true })
    delete process.env.M2_WORKSPACE_ROOT
    delete process.env.M2_DOC_ROOT
    delete process.env.M2_MAX_TOOL_STEPS
    delete process.env.M2_VECTOR_SEARCH_URL
    delete process.env.M2_VECTOR_SEARCH_TOKEN
    delete process.env.M2_WMX3_BRIDGE_URL
    delete process.env.M2_WMX3_BRIDGE_TOKEN
    vi.unstubAllGlobals()
  })

  it('exposes exactly six native tools and enforces the step ceiling', async () => {
    expect([...fixture.tools.keys()]).toEqual(['grep', 'vector_search', 'read', 'write', 'edit', 'wmx3_submit'])
    const preStep = fixture.handlers.get('agent/pre-step')?.[0]
    expect(preStep).toBeTypeOf('function')
    const next = vi.fn(async () => ({ kind: 'enter', messages: [] }))
    await expect(preStep?.({ step: 12 }, next)).resolves.toEqual({ kind: 'enter', messages: [] })
    await expect(preStep?.({ step: 13 }, next)).resolves.toEqual({ kind: 'reject' })
  })

  it('queries the authenticated vector bridge without creating a mutation gate', async () => {
    const agent = fixture.agent()
    const requestBodies: any[] = []
    const fetchMock = vi.fn(async (_url: string, init?: RequestInit) => {
      requestBodies.push(JSON.parse(String(init?.body)))
      return new Response(JSON.stringify({
        schema_version: 1,
        request_id: 'call-vector',
        query: 'StartPos motion command',
        collection: 'api_symbols',
        top_k: 1,
        searched_collections: ['api_symbols'],
        hits: [{
          rank: 1,
          id: 'api-start-pos',
          collection_key: 'api_symbols',
          distance: 0.125,
          read_path: 'wmx3_kb/grep_docs/api/Test.md',
          start_line: 2,
          end_line: 3,
          excerpt: 'beta\ngamma',
          excerpt_truncated: false,
          metadata: { collection_key: 'api_symbols' },
        }],
      }), { status: 200 })
    })
    vi.stubGlobal('fetch', fetchMock)

    const result = await fixture.execute('vector_search', {
      query: '  StartPos motion command  ',
      collection: 'api_symbols',
      top_k: 1,
    }, agent, 'call-vector')

    expect(result.hits[0]).toMatchObject({
      rank: 1,
      read_path: 'wmx3_kb/grep_docs/api/Test.md',
      start_line: 2,
    })
    expect(result.content).toContain('cosine distance 0.125000')
    expect(requestBodies).toEqual([{
      schema_version: 1,
      request_id: 'call-vector',
      query: 'StartPos motion command',
      collection: 'api_symbols',
      top_k: 1,
    }])
    await expect(fixture.execute('write', {
      file_path: 'Program.cpp',
      content: 'arbitrary source after optional vector search\n',
    }, agent)).resolves.toMatchObject({ operation: 'update' })
  })

  it('rejects invalid vector arguments and malformed bridge results', async () => {
    const agent = fixture.agent()
    const fetchMock = vi.fn(async () => new Response(JSON.stringify({
      schema_version: 1,
      request_id: 'wrong-call',
      query: 'motion',
      collection: 'all',
      top_k: 5,
      searched_collections: ['api_symbols'],
      hits: [],
    }), { status: 200 }))
    vi.stubGlobal('fetch', fetchMock)

    await expect(fixture.execute('vector_search', {
      query: 'motion', top_k: 9,
    }, agent)).rejects.toThrow(/top_k.*1\.\.8/)
    expect(fetchMock).not.toHaveBeenCalled()
    await expect(fixture.execute('vector_search', {
      query: 'motion',
    }, agent, 'call-vector')).rejects.toThrow(/mismatched request_id/)
    await expect(fixture.execute('write', {
      file_path: 'Program.cpp', content: 'arbitrary source without retrieval\n',
    }, agent)).resolves.toMatchObject({ operation: 'update' })
  })

  it('rejects traversal and symlinks while allowing bounded document reads', async () => {
    const agent = fixture.agent()
    await expect(fixture.execute('read', { file_path: '../secret' }, agent)).rejects.toThrow(/relative and confined/)
    await writeFile(resolve(fixture.root, 'outside.md'), 'outside\n', 'utf8')
    await symlink(resolve(fixture.root, 'outside.md'), resolve(fixture.docs, 'wmx3_kb/grep_docs/api/link.md'))
    await expect(
      fixture.execute('read', { file_path: 'wmx3_kb/grep_docs/api/link.md' }, agent),
    ).rejects.toThrow(/symbolic links are not allowed/)

    const result = await fixture.execute(
      'read',
      { file_path: 'wmx3_kb/grep_docs/api/Test.md', offset: 2, limit: 1 },
      agent,
    )
    expect(result.lines).toEqual([{ number: 2, text: 'beta' }])
    expect(result.hasMore).toBe(true)
    expect(result.content).toContain('More lines remain; continue with offset 3.')
    await expect(
      fixture.execute('read', { file_path: 'wmx3_kb/grep_docs/api/Test.md', limit: 2001 }, agent),
    ).rejects.toThrow(/1\.\.2000/)

    const program = await fixture.execute(
      'read',
      { file_path: 'Program.cpp', offset: 1, limit: 2 },
      agent,
    )
    const template = await fixture.execute(
      'read',
      { file_path: 'ProgramTemplate.cpp', offset: 1, limit: 2 },
      agent,
    )
    expect(program.lines).toEqual(template.lines)
    await expect(
      fixture.execute('grep', { pattern: 'RunTask', path: 'ProgramTemplate.cpp' }, agent),
    ).rejects.toThrow(/not ProgramTemplate\.cpp/)
    fixture.setRipgrep('', 1)
    await fixture.execute(
      'grep',
      { pattern: 'absent', path: 'wmx3_kb/grep_docs/api' },
      agent,
    )
    await expect(
      fixture.execute('write', {
        file_path: 'ProgramTemplate.cpp', content: validProgram(fixture.template),
      }, agent),
    ).rejects.toThrow(/only Program\.cpp/)
    await expect(
      fixture.execute('edit', {
        file_path: 'ProgramTemplate.cpp', old_string: 'x', new_string: 'y',
      }, agent),
    ).rejects.toThrow(/only Program\.cpp/)
  })

  it('runs packaged ripgrep through fixed argv and caps matches, lines, and inline output', async () => {
    const agent = fixture.agent()
    const file = await realpath(resolve(fixture.docs, 'wmx3_kb/grep_docs/api/Test.md'))
    fixture.setRipgrep(
      Array.from({ length: 300 }, (_, index) => rgMatch(file, index + 1, 'x'.repeat(4_000))).join('\n'),
    )
    const result = await fixture.execute(
      'grep',
      { pattern: 'x; touch /tmp/never', path: 'wmx3_kb/grep_docs/api', include: '*.md' },
      agent,
    )
    expect(result.totalMatches).toBe(300)
    expect(result.matches).toHaveLength(250)
    expect(result.truncated).toBe(true)
    expect(Buffer.byteLength(result.matches[0].line, 'utf8')).toBeLessThan(2_100)
    expect(Buffer.byteLength(result.content, 'utf8')).toBeLessThanOrEqual(50_000)
    const spec = fixture.spawn.mock.calls[0]?.[0] as { argv: string[]; shell?: unknown }
    expect(spec.argv).toEqual(expect.arrayContaining([
      '--no-config',
      '--json',
      '--regexp=x; touch /tmp/never',
      '--glob=*.md',
      '--',
      await realpath(resolve(fixture.docs, 'wmx3_kb/grep_docs/api')),
    ]))
    expect(spec).not.toHaveProperty('shell')
  })

  it('writes arbitrary Program.cpp content without prior grep or read', async () => {
    const agent = fixture.agent()
    const arbitrary = 'not a fixed template\nTASK_METADATA may be anything\n'
    await expect(
      fixture.execute('write', { file_path: 'nested/Program.cpp', content: arbitrary }, agent),
    ).rejects.toThrow(/only Program\.cpp/)
    const written = await fixture.execute(
      'write',
      { file_path: 'Program.cpp', content: arbitrary },
      agent,
    )
    expect(written.operation).toBe('update')
    expect(await readFile(resolve(fixture.workspace, 'Program.cpp'), 'utf8')).toBe(arbitrary)
    expect((await readdir(fixture.workspace)).filter(name => name.includes('.tmp'))).toEqual([])
  })

  it('allows metadata/body edits and replace_all without template validation', async () => {
    const agent = fixture.agent()
    const axes = await fixture.execute('edit', {
      file_path: 'Program.cpp',
      old_string: 'const std::vector<int> Axes{};',
      new_string: 'const auto Axes = custom_axes;',
    }, agent)
    expect(axes.replacements).toBe(1)

    const clearedBody = replaceRegion(
      await readFile(resolve(fixture.workspace, 'Program.cpp'), 'utf8'),
      'TASK_BODY',
      '',
    )
    await fixture.execute('write', {
      file_path: 'Program.cpp',
      content: `${clearedBody}\nrepeat repeat repeat\n`,
    }, agent)
    const replaced = await fixture.execute('edit', {
      file_path: 'Program.cpp',
      old_string: 'repeat',
      new_string: 'changed',
      replace_all: true,
    }, agent)
    expect(replaced.replacements).toBe(3)
    expect(await readFile(resolve(fixture.workspace, 'Program.cpp'), 'utf8')).toContain('changed changed changed')
    await expect(fixture.execute('edit', {
      file_path: 'Program.cpp', old_string: 'changed', new_string: 'once',
    }, agent)).rejects.toThrow(/unless replace_all=true; found 3/)
    await expect(fixture.execute('edit', {
      file_path: 'Program.cpp', old_string: 'missing', new_string: 'x',
    }, agent)).rejects.toThrow(/not found/)
  })

  it('submits the untouched starter file without grep, read, or mutation', async () => {
    const agent = fixture.agent()
    const raw = await readFile(resolve(fixture.workspace, 'Program.cpp'))
    const fetchMock = vi.fn(async (_url: string, init: RequestInit) => {
      const requestBody = JSON.parse(String(init.body))
      expect(requestBody).toEqual({
        schema_version: 1,
        attempt_id: 'submit-untouched',
        expected_sha256: createHash('sha256').update(raw).digest('hex'),
      })
      return new Response(JSON.stringify({
        schema_version: 1,
        status: 'repairable_failure',
        attempt_id: 'submit-untouched',
        candidate_index: 0,
        code_sha256: requestBody.expected_sha256,
        bytes: raw.byteLength,
        error_kind: 'wmx3_build',
        repairable: true,
        diagnostics: 'starter did not build',
        build: { returncode: 1 },
        run: null,
        content: 'repair and submit again',
      }), { status: 200 })
    })
    vi.stubGlobal('fetch', fetchMock)
    const result = await fixture.execute('wmx3_submit', {}, agent, 'submit-untouched')
    expect(result.status).toBe('repairable_failure')
    expect(fetchMock).toHaveBeenCalledTimes(1)
  })

  it('submits through the bridge with idempotent retry and concludes terminal results', async () => {
    const agent = fixture.agent()
    expect(fixture.handlers.get('tools/pre-execute')).toBeUndefined()
    const code = validProgram(fixture.template)
    await fixture.execute('write', { file_path: 'Program.cpp', content: code }, agent, 'call-write')
    const requestBodies: unknown[] = []
    const fetchMock = vi.fn(async (_url: string, init: RequestInit) => {
      expect(init.headers).toMatchObject({ authorization: 'Bearer test-bridge-token' })
      const requestBody = JSON.parse(String(init.body))
      requestBodies.push(requestBody)
      expect(requestBody).toMatchObject({
        schema_version: 1,
        attempt_id: 'call-submit',
      })
      if (requestBodies.length === 1) throw new TypeError('simulated lost loopback response')
      return new Response(JSON.stringify({
        schema_version: 1,
        status: 'success',
        attempt_id: 'call-submit',
        candidate_index: 0,
        code_sha256: 'a'.repeat(64),
        bytes: Buffer.byteLength(code),
        error_kind: null,
        repairable: false,
        diagnostics: '',
        build: { returncode: 0 },
        run: { returncode: 0 },
        content: 'WMX3 success',
      }), { status: 200 })
    })
    vi.stubGlobal('fetch', fetchMock)
    const result = await fixture.execute('wmx3_submit', {}, agent, 'call-submit')
    expect(result.status).toBe('success')
    expect(fetchMock).toHaveBeenCalledTimes(2)
    expect(requestBodies[0]).toEqual(requestBodies[1])
    expect(agent.concludeTurn).toHaveBeenCalledTimes(1)

    const stopping = fixture.handlers.get('agent/turn-stopping')?.[0]
    await stopping?.({ agent, turn: 1 })
    expect(agent.steer).not.toHaveBeenCalled()
  })

  it('does not gate submit on a preceding failed edit or final-call ordering', async () => {
    const agent = fixture.agent()
    const fetchMock = vi.fn(async (_url: string, init: RequestInit) => {
      const requestBody = JSON.parse(String(init.body))
      return new Response(JSON.stringify({
        schema_version: 1,
        status: 'repairable_failure',
        attempt_id: requestBody.attempt_id,
        candidate_index: 0,
        code_sha256: requestBody.expected_sha256,
        bytes: 1,
        error_kind: 'wmx3_build',
        repairable: true,
        diagnostics: 'compiler error',
        build: { returncode: 1 },
        run: null,
        content: 'repair and submit again',
      }), { status: 200 })
    })
    vi.stubGlobal('fetch', fetchMock)
    agent.session.events.push({
      type: 'assistant/message',
      data: {
        turn: 1,
        step: 2,
        message: {
          content: [
            { type: 'tool-call', id: 'failed-edit', name: 'edit', arguments: '{}' },
            { type: 'tool-call', id: 'submit-after-failure', name: 'wmx3_submit', arguments: '{}' },
          ],
        },
      },
    })
    await expect(fixture.execute('edit', {
      file_path: 'Program.cpp', old_string: 'does-not-exist', new_string: 'x',
    }, agent, 'failed-edit')).rejects.toThrow(/not found/)
    await expect(
      fixture.execute('wmx3_submit', {}, agent, 'submit-after-failure'),
    ).resolves.toMatchObject({ status: 'repairable_failure' })

    agent.session.events.push({
      type: 'assistant/message',
      data: {
        turn: 1,
        step: 3,
        message: {
          content: [
            { type: 'tool-call', id: 'submit-not-last', name: 'wmx3_submit', arguments: '{}' },
            { type: 'tool-call', id: 'read-after-submit', name: 'read', arguments: '{}' },
          ],
        },
      },
    })
    await expect(
      fixture.execute('wmx3_submit', {}, agent, 'submit-not-last'),
    ).resolves.toMatchObject({ status: 'repairable_failure' })
    expect(fetchMock).toHaveBeenCalledTimes(2)
  })

  it('keeps repairable WMX3 failures in the same turn and rejects text SUBMIT', async () => {
    const agent = fixture.agent()
    fixture.setRipgrep('', 1)
    await fixture.execute('grep', { pattern: 'none', path: 'wmx3_kb/grep_docs/api' }, agent)
    await fixture.execute('read', { file_path: 'Program.cpp' }, agent)
    await fixture.execute('write', {
      file_path: 'Program.cpp', content: validProgram(fixture.template),
    }, agent)
    agent.session.events.push({
      type: 'assistant/message',
      data: {
        turn: 1,
        step: 2,
        message: {
          content: [{ type: 'tool-call', id: 'repairable-submit', name: 'wmx3_submit', arguments: '{}' }],
        },
      },
    })
    vi.stubGlobal('fetch', vi.fn(async () => new Response(JSON.stringify({
      schema_version: 1,
      status: 'repairable_failure',
      attempt_id: 'repairable-submit',
      candidate_index: 0,
      code_sha256: 'b'.repeat(64),
      bytes: 123,
      error_kind: 'wmx3_build',
      repairable: true,
      diagnostics: 'compiler error',
      build: { returncode: 1 },
      run: null,
      content: 'repair and submit again',
    }), { status: 200 })))
    const result = await fixture.execute('wmx3_submit', {}, agent, 'repairable-submit')
    expect(result.status).toBe('repairable_failure')
    expect(agent.concludeTurn).not.toHaveBeenCalled()

    const stopping = fixture.handlers.get('agent/turn-stopping')?.[0]
    agent.session.events.push({
      type: 'assistant/message',
      data: { turn: 2, message: { content: [{ type: 'text', text: 'SUBMIT' }] } },
    })
    await stopping?.({ agent, turn: 2 })
    expect(agent.steer).toHaveBeenCalledTimes(1)
    expect(agent.steer.mock.calls[0]?.[0].content[0].text).toContain('Text SUBMIT is obsolete')
  })
})
