/** M2 owner plugin: six native tools plus the single-file WMX3 protocol. */

import { createHash, randomUUID } from 'node:crypto'
import {
  lstat,
  mkdir,
  open,
  readFile,
  realpath,
  rename,
  stat,
  unlink,
} from 'node:fs/promises'
import { basename, dirname, isAbsolute, posix, relative, resolve, sep } from 'node:path'
import { registerVectorSearchTool } from '../../../../../shared/userlib/vector_search_tool.ts'
import type { Context } from '../../../../../shared/deepseek_harness/harness_agent/vendor/cordis/lib/types/index.js'
// M2 publishes one runtime bundle plus declarations under lib/types. Import the
// bundle for correct package-root resource resolution, then restore its emitted
// declaration type below.
// @ts-expect-error M2 intentionally emits the bundle declaration at lib/types/index.d.ts.
import { createUserMessage as bundledCreateUserMessage } from '../../../../../shared/deepseek_harness/harness_agent/packages/llm/llm/lib/index.js'
// @ts-expect-error M2 intentionally emits the bundle declaration at lib/types/index.d.ts.
import { defineTool as bundledDefineTool } from '../../../../../shared/deepseek_harness/harness_agent/packages/core/tools/lib/index.js'
import type {
  JsonValue,
  ToolDefinition,
  ToolExecution,
  ToolRunContext,
} from '../../../../../shared/deepseek_harness/harness_agent/packages/core/tools/lib/types/index.js'
// @ts-expect-error M2 intentionally emits the bundle declaration at lib/types/index.d.ts.
import * as bundledFsSearch from '../../../../../shared/deepseek_harness/harness_agent/packages/fs/tool-fs-search/lib/index.js'

const createUserMessage = bundledCreateUserMessage as typeof import('../../../../../shared/deepseek_harness/harness_agent/packages/llm/llm/lib/types/index.js').createUserMessage
const defineTool = bundledDefineTool as typeof import('../../../../../shared/deepseek_harness/harness_agent/packages/core/tools/lib/types/index.js').defineTool
const { parseGrepMatches, previewLine, runRipgrep } = bundledFsSearch as typeof import('../../../../../shared/deepseek_harness/harness_agent/packages/fs/tool-fs-search/lib/types/index.js')

export const name = 'm2-tools'
export const inject = ['tools', 'subprocess']

const DOC_PATHS = [
  'wmx3_kb/grep_docs/api',
  'wmx3_kb/grep_docs/guide',
  'SampleCode/WMX3API_MCEval_Samplecodes_cpp.txt',
] as const
const PROGRAM_PATH = 'Program.cpp'
const TEMPLATE_SNAPSHOT_PATH = 'ProgramTemplate.cpp'

const MAX_SOURCE_BYTES = 10 * 1024 * 1024
const MAX_READ_FILE_BYTES = 16 * 1024 * 1024
const READ_MAX_LINES = 2_000
const READ_MAX_BYTES = 50 * 1024
const READ_MAX_LINE_BYTES = 2_000
const GREP_MAX_MATCHES = 250
const GREP_MAX_LINE_BYTES = 2_000
const GREP_RAW_OUTPUT_MAX_BYTES = 20_000_000
const GREP_STDERR_MAX_BYTES = 64 * 1024
const GREP_GRACE_MS = 3_000
const GREP_TIMEOUT_MS = 30_000
const GREP_INLINE_MAX_BYTES = 50_000

interface Roots {
  workspace: string
  docs: string
  maxSteps: number
  vectorSearchUrl: string
  vectorSearchToken: string
  wmx3BridgeUrl: string
  wmx3BridgeToken: string
}

interface AgentState {
  terminalWmx3Result: boolean
}

interface ResolvedTarget {
  absolute: string
  logical: string
  root: string
  kind: 'docs' | 'workspace'
}

type ToolValue = Record<string, JsonValue> & { content: string }

const OUTPUT_SCHEMA = { type: 'object', additionalProperties: true } as const
const WMX3_STATUSES = new Set(['success', 'repairable_failure', 'rejected', 'terminal_failure'])

function requiredEnv(name: string): string {
  const value = process.env[name]?.trim()
  if (!value) throw new Error(`${name} is required for the runtime`)
  return value
}

function positiveIntegerEnv(name: string, fallback: number): number {
  const raw = process.env[name]
  if (raw === undefined || raw === '') return fallback
  const value = Number(raw)
  if (!Number.isInteger(value) || value < 1) throw new Error(`${name} must be a positive integer`)
  return value
}

function loopbackBridgeUrl(value: string, environmentName: string): string {
  const parsed = new URL(value)
  if (parsed.protocol !== 'http:'
    || parsed.hostname !== '127.0.0.1'
    || parsed.username !== ''
    || parsed.password !== '') {
    throw new Error(`${environmentName} must be an authenticated 127.0.0.1 HTTP endpoint`)
  }
  return parsed.toString()
}

function normalizeLogicalPath(value: string): string {
  const normalized = value.replaceAll('\\', '/')
  if (value.trim().length === 0
    || posix.isAbsolute(normalized)
    || isAbsolute(value)
    || /^[A-Za-z]:\//.test(normalized)) {
    throw new Error(`path must be relative and confined: ${JSON.stringify(value)}`)
  }
  const parts = normalized.split('/')
  if (parts.some(part => part === '' || part === '.' || part === '..')) {
    throw new Error(`path must be relative and confined: ${JSON.stringify(value)}`)
  }
  return parts.join('/')
}

function isDocPath(logical: string): boolean {
  return DOC_PATHS.some(root => logical === root || logical.startsWith(`${root}/`))
}

function isContained(root: string, candidate: string): boolean {
  const rel = relative(root, candidate)
  return rel === '' || (rel !== '..' && !rel.startsWith(`..${sep}`) && !isAbsolute(rel))
}

async function assertSafePath(root: string, absolute: string, mustExist: boolean): Promise<void> {
  if (!isContained(root, absolute)) throw new Error('resolved path escaped its configured root')
  const rel = relative(root, absolute)
  let current = root
  const parts = rel === '' ? [] : rel.split(sep)
  for (let index = 0; index < parts.length; index += 1) {
    current = resolve(current, parts[index]!)
    try {
      const info = await lstat(current)
      if (info.isSymbolicLink()) throw new Error(`symbolic links are not allowed: ${current}`)
      if (index < parts.length - 1 && !info.isDirectory()) {
        throw new Error(`path component is not a directory: ${current}`)
      }
    } catch (error: unknown) {
      const code = (error as { code?: unknown }).code
      if (code === 'ENOENT' && !mustExist && index === parts.length - 1) return
      throw error
    }
  }
  if (mustExist) await lstat(absolute)
}

async function resolveReadable(roots: Roots, value: string): Promise<ResolvedTarget> {
  const logical = normalizeLogicalPath(value)
  if (isDocPath(logical)) {
    const absolute = resolve(roots.docs, ...logical.split('/'))
    await assertSafePath(roots.docs, absolute, true)
    return { absolute, logical, root: roots.docs, kind: 'docs' }
  }
  if (logical !== PROGRAM_PATH && logical !== TEMPLATE_SNAPSHOT_PATH) {
    throw new Error('Workspace Read access is limited to Program.cpp or ProgramTemplate.cpp')
  }
  const absolute = resolve(roots.workspace, logical)
  await assertSafePath(roots.workspace, absolute, true)
  return { absolute, logical, root: roots.workspace, kind: 'workspace' }
}

async function resolveSearchable(roots: Roots, value: string): Promise<ResolvedTarget> {
  const logical = normalizeLogicalPath(value)
  if (isDocPath(logical)) {
    const absolute = resolve(roots.docs, ...logical.split('/'))
    await assertSafePath(roots.docs, absolute, true)
    return { absolute, logical, root: roots.docs, kind: 'docs' }
  }
  if (logical !== PROGRAM_PATH) {
    throw new Error('Grep may search documentation or Program.cpp, not ProgramTemplate.cpp')
  }
  const absolute = resolve(roots.workspace, logical)
  await assertSafePath(roots.workspace, absolute, true)
  return { absolute, logical, root: roots.workspace, kind: 'workspace' }
}

async function resolveMutable(roots: Roots, value: string, mustExist: boolean): Promise<ResolvedTarget> {
  const logical = normalizeLogicalPath(value)
  if (logical !== PROGRAM_PATH) throw new Error('Write/Edit may target only Program.cpp')
  const absolute = resolve(roots.workspace, logical)
  await assertSafePath(roots.workspace, absolute, mustExist)
  return { absolute, logical, root: roots.workspace, kind: 'workspace' }
}

function sha256(data: Uint8Array | string): string {
  return createHash('sha256').update(data).digest('hex')
}

function utf8Prefix(value: string, maxBytes: number): string {
  const raw = Buffer.from(value, 'utf8')
  if (raw.byteLength <= maxBytes) return value
  return `${raw.subarray(0, maxBytes).toString('utf8').replace(/\uFFFD$/u, '')}... (truncated)`
}

function boundedText(value: string, maxBytes: number): string {
  const raw = Buffer.from(value, 'utf8')
  if (raw.byteLength <= maxBytes) return value
  const marker = '\n... output truncated; narrow the request ...\n'
  const markerBytes = Buffer.byteLength(marker)
  const budget = Math.max(0, maxBytes - markerBytes)
  const head = raw.subarray(0, Math.floor(budget * 0.8)).toString('utf8').replace(/\uFFFD$/u, '')
  const tail = raw.subarray(raw.byteLength - Math.ceil(budget * 0.2)).toString('utf8').replace(/^\uFFFD/u, '')
  return `${head}${marker}${tail}`
}

function formatMatches(matches: Array<{ path: string; lineNumber: number; line: string }>): string {
  const grouped = new Map<string, Array<{ lineNumber: number; line: string }>>()
  for (const match of matches) {
    const group = grouped.get(match.path) ?? []
    group.push({ lineNumber: match.lineNumber, line: match.line })
    grouped.set(match.path, group)
  }
  return [...grouped.entries()]
    .map(([path, rows]) => `${path}\n${rows.map(row => `Line ${row.lineNumber}: ${row.line}`).join('\n')}`)
    .join('\n\n')
}

function mapMatchPath(target: ResolvedTarget, pathValue: string): string {
  const absolute = isAbsolute(pathValue) ? resolve(pathValue) : resolve(target.root, pathValue)
  if (!isContained(target.root, absolute)) throw new Error('ripgrep returned a path outside the approved root')
  const rel = relative(target.root, absolute).split(sep).join('/')
  return target.kind === 'docs' ? rel : rel || basename(absolute)
}

async function atomicWrite(target: string, data: Uint8Array): Promise<void> {
  await mkdir(dirname(target), { recursive: true })
  const temporary = resolve(dirname(target), `.${basename(target)}.${randomUUID()}.tmp`)
  let handle: Awaited<ReturnType<typeof open>> | undefined
  try {
    handle = await open(temporary, 'wx', 0o600)
    await handle.writeFile(data)
    await handle.sync()
    await handle.close()
    handle = undefined
    await rename(temporary, target)
    const directory = await open(dirname(target), 'r')
    try { await directory.sync() } finally { await directory.close() }
  } catch (error: unknown) {
    if (handle !== undefined) await handle.close().catch(() => undefined)
    await unlink(temporary).catch(() => undefined)
    throw error
  }
}

async function readUtf8File(pathValue: string, maxBytes: number): Promise<{ raw: Buffer; text: string }> {
  const info = await stat(pathValue)
  if (!info.isFile()) throw new Error('target is not a regular file')
  if (info.size > maxBytes) throw new Error(`file exceeds ${maxBytes} bytes`)
  const raw = await readFile(pathValue)
  let text: string
  try {
    text = new TextDecoder('utf-8', { fatal: true }).decode(raw)
  } catch (error: unknown) {
    throw new Error(`file is not valid UTF-8: ${String(error)}`)
  }
  return { raw, text: text.replace(/^\uFEFF/u, '') }
}

function stateFor(
  states: WeakMap<object, AgentState>,
  agent: object | undefined,
): AgentState {
  if (agent === undefined) throw new Error('Tools require an owning Agent session')
  const existing = states.get(agent)
  if (existing !== undefined) return existing
  const state = { terminalWmx3Result: false }
  states.set(agent, state)
  return state
}

function parseBridgeResponse(raw: string, expectedAttemptId: string): ToolValue {
  let payload: Record<string, JsonValue>
  try {
    const candidate = JSON.parse(raw) as unknown
    if (typeof candidate !== 'object' || candidate === null || Array.isArray(candidate)) {
      throw new Error('response is not a JSON object')
    }
    payload = candidate as Record<string, JsonValue>
  } catch (error: unknown) {
    throw new Error(`WMX3 bridge returned invalid JSON: ${String(error)}`)
  }
  if (payload.schema_version !== 1) throw new Error('WMX3 bridge returned an unsupported schema version')
  if (payload.attempt_id !== expectedAttemptId) throw new Error('WMX3 bridge returned a mismatched attempt_id')
  if (typeof payload.status !== 'string' || !WMX3_STATUSES.has(payload.status)) {
    throw new Error('WMX3 bridge returned an invalid status')
  }
  if (typeof payload.repairable !== 'boolean') throw new Error('WMX3 bridge omitted repairable')
  if (typeof payload.content !== 'string' || payload.content.length === 0) {
    throw new Error('WMX3 bridge returned no model-facing content')
  }
  return payload as ToolValue
}

async function invokeWmx3Bridge(
  roots: Roots,
  exec: ToolRunContext,
  expectedSha256: string,
): Promise<ToolValue> {
  const attemptId = String(exec.callId)
  const body = JSON.stringify({
    schema_version: 1,
    attempt_id: attemptId,
    expected_sha256: expectedSha256,
  })
  let lastNetworkError: unknown
  for (let requestIndex = 0; requestIndex < 2; requestIndex += 1) {
    let response: Response
    try {
      response = await fetch(roots.wmx3BridgeUrl, {
        method: 'POST',
        headers: {
          authorization: `Bearer ${roots.wmx3BridgeToken}`,
          'content-type': 'application/json',
        },
        body,
        signal: exec.signal,
      })
    } catch (error: unknown) {
      if (exec.signal.aborted) throw error
      lastNetworkError = error
      if (requestIndex === 0) continue
      throw new Error(`WMX3 bridge request failed after an idempotent retry: ${String(error)}`)
    }
    let responseText: string
    try {
      responseText = await response.text()
    } catch (error: unknown) {
      if (exec.signal.aborted) throw error
      lastNetworkError = error
      if (requestIndex === 0) continue
      throw new Error(`WMX3 bridge response was lost after an idempotent retry: ${String(error)}`)
    }
    if (!response.ok) {
      if (response.status >= 500 && requestIndex === 0) continue
      throw new Error(
        `WMX3 bridge HTTP ${response.status}: ${boundedText(responseText, 8_192)}`,
      )
    }
    return parseBridgeResponse(responseText, attemptId)
  }
  throw new Error(`WMX3 bridge request failed: ${String(lastNetworkError)}`)
}

function toolValueContent(value: unknown): string {
  if (typeof value !== 'object' || value === null) return String(value)
  const content = (value as { content?: unknown }).content
  return typeof content === 'string' ? content : JSON.stringify(value)
}

function latestAssistant(agent: { session: { events: readonly any[] } }, turn?: number): any | undefined {
  return [...agent.session.events].reverse().find(event => event.type === 'assistant/message'
    && (turn === undefined || event.data.turn === turn))
}

function visibleAssistantText(event: any): string {
  const content = event?.data?.message?.content
  if (!Array.isArray(content)) return ''
  return content.filter(block => block?.type === 'text').map(block => String(block.text ?? '')).join('')
}

function protocolMessage(text: string) {
  return createUserMessage({
    content: [{ type: 'text', text: text }],
    source: { kind: 'plugin', plugin: name },
  })
}

export async function apply(ctx: Context): Promise<void> {
  const configuredWorkspace = resolve(requiredEnv('M2_WORKSPACE_ROOT'))
  const configuredDocs = resolve(requiredEnv('M2_DOC_ROOT'))
  const workspace = await realpath(configuredWorkspace)
  const docs = await realpath(configuredDocs)
  if ((await lstat(configuredWorkspace)).isSymbolicLink()) throw new Error('M2_WORKSPACE_ROOT must not be a symlink')
  if ((await lstat(configuredDocs)).isSymbolicLink()) throw new Error('M2_DOC_ROOT must not be a symlink')
  const roots: Roots = {
    workspace,
    docs,
    maxSteps: positiveIntegerEnv('M2_MAX_TOOL_STEPS', 24),
    vectorSearchUrl: loopbackBridgeUrl(
      requiredEnv('M2_VECTOR_SEARCH_URL'),
      'M2_VECTOR_SEARCH_URL',
    ),
    vectorSearchToken: requiredEnv('M2_VECTOR_SEARCH_TOKEN'),
    wmx3BridgeUrl: loopbackBridgeUrl(
      requiredEnv('M2_WMX3_BRIDGE_URL'),
      'M2_WMX3_BRIDGE_URL',
    ),
    wmx3BridgeToken: requiredEnv('M2_WMX3_BRIDGE_TOKEN'),
  }
  const states = new WeakMap<object, AgentState>()

  ctx.on('agent/pre-step', async ({ step }, next) => {
    if (step > roots.maxSteps) return { kind: 'reject' }
    return next()
  })

  ctx.tools.register(defineTool({
    name: 'grep',
    description: 'Search WMX3 API Markdown, Guide, SampleCode, or Program.cpp with ripgrep. ProgramTemplate.cpp is intentionally not searchable. path is required.',
    parameters: {
      pattern: { type: 'string', required: true, description: 'Non-empty ripgrep regular expression.' },
      path: { type: 'string', required: true, description: `One allowed path: ${DOC_PATHS.join(', ')}, or Program.cpp.` },
      include: { type: 'string', description: 'One positive file glob such as *.md or *.{md,txt}.' },
    },
    output: {
      schema: OUTPUT_SCHEMA,
      render: (_args, value) => [{ type: 'text', text: toolValueContent(value) }],
    },
    async execute(args, exec): Promise<ToolValue> {
      if (args.pattern.length === 0) throw new Error('pattern must be non-empty')
      if (args.include !== undefined) {
        if (args.include.trim() === '' || args.include.startsWith('!')) throw new Error('include must be one positive glob')
        let depth = 0
        for (const char of args.include) {
          if (char === '{') depth += 1
          else if (char === '}') depth = Math.max(0, depth - 1)
          else if (char === ',' && depth === 0) throw new Error('include must be one glob; use {a,b} alternation')
        }
      }
      const target = await resolveSearchable(roots, args.path)
      const argv = ['--json', `--regexp=${args.pattern}`]
      if (args.include !== undefined) argv.push(`--glob=${args.include}`)
      argv.push('--', target.absolute)
      const timeout = AbortSignal.timeout(GREP_TIMEOUT_MS)
      const signal = AbortSignal.any([exec.signal, timeout])
      const run = await runRipgrep(
        ctx,
        { ...exec, signal } as ToolExecution,
        'grep',
        argv,
        GREP_RAW_OUTPUT_MAX_BYTES,
        GREP_GRACE_MS,
        GREP_STDERR_MAX_BYTES,
      )
      const mapped = parseGrepMatches(run.stdout).map(match => ({
        path: mapMatchPath(target, match.path),
        lineNumber: match.lineNumber,
        line: previewLine(match.line, GREP_MAX_LINE_BYTES),
      }))
      const matches = mapped.slice(0, GREP_MAX_MATCHES)
      const truncated = matches.length < mapped.length
      const body = matches.length === 0 ? 'No matches found' : formatMatches(matches)
      const header = matches.length === 0
        ? body
        : `Found ${matches.length}${truncated ? ` of ${mapped.length}` : ''} match${mapped.length === 1 ? '' : 'es'}\n\n${body}`
      const content = boundedText(
        `${header}${truncated ? '\n\nResults were truncated; narrow pattern, path, or include.' : ''}`,
        GREP_INLINE_MAX_BYTES,
      )
      return { path: target.logical, totalMatches: mapped.length, truncated, matches, content }
    },
  }))

  registerVectorSearchTool<ToolDefinition>(tool => ctx.tools.register(tool), defineTool, roots)

  ctx.tools.register(defineTool({
    name: 'read',
    description: 'Read a bounded UTF-8 line window from an allowed WMX3 document, Program.cpp, or read-only ProgramTemplate.cpp.',
    parameters: {
      file_path: { type: 'string', required: true, description: 'Allowed documentation path, Program.cpp, or ProgramTemplate.cpp.' },
      offset: { type: 'integer', description: '1-based first line; defaults to 1.' },
      limit: { type: 'integer', description: `Maximum lines; defaults to and cannot exceed ${READ_MAX_LINES}.` },
    },
    output: {
      schema: OUTPUT_SCHEMA,
      render: (_args, value) => [{ type: 'text', text: toolValueContent(value) }],
    },
    async execute(args, exec): Promise<ToolValue> {
      const offset = args.offset ?? 1
      const limit = args.limit ?? READ_MAX_LINES
      if (!Number.isInteger(offset) || offset < 1) throw new Error('offset must be a positive integer')
      if (!Number.isInteger(limit) || limit < 1 || limit > READ_MAX_LINES) {
        throw new Error(`limit must be an integer in 1..${READ_MAX_LINES}`)
      }
      const target = await resolveReadable(roots, args.file_path)
      const { text } = await readUtf8File(target.absolute, MAX_READ_FILE_BYTES)
      const endsWithNewline = text.endsWith('\n')
      const allLines = text.split('\n')
      if (endsWithNewline) allLines.pop()
      const retained: Array<{ number: number; text: string }> = []
      let retainedBytes = 0
      let truncatedByBytes = false
      for (let index = offset - 1; index < allLines.length && retained.length < limit; index += 1) {
        const line = utf8Prefix(allLines[index] ?? '', READ_MAX_LINE_BYTES)
        const rendered = `L${index + 1}: ${line}`
        const bytes = Buffer.byteLength(`${rendered}\n`)
        if (retained.length > 0 && retainedBytes + bytes > READ_MAX_BYTES) {
          truncatedByBytes = true
          break
        }
        retained.push({ number: index + 1, text: line })
        retainedBytes += bytes
      }
      const lastLine = retained.at(-1)?.number ?? offset - 1
      const hasMore = truncatedByBytes || lastLine < allLines.length
      const content = [
        `<path>${target.logical}</path>`,
        `<line-range>${offset}-${lastLine} of ${allLines.length}</line-range>`,
        '<content>',
        ...retained.map(line => `L${line.number}: ${line.text}`),
        '</content>',
        ...(hasMore ? [`More lines remain; continue with offset ${lastLine + 1}.`] : []),
      ].join('\n')
      return {
        path: target.logical,
        offset,
        totalLines: allLines.length,
        endsWithNewline,
        truncatedByBytes,
        hasMore,
        lines: retained,
        content,
      }
    },
  }))

  ctx.tools.register(defineTool({
    name: 'write',
    description: 'Atomically replace the complete Program.cpp with the supplied UTF-8 text.',
    parameters: {
      file_path: { type: 'string', required: true, description: 'Must be exactly Program.cpp.' },
      content: { type: 'string', required: true, description: 'Complete Program.cpp content.' },
    },
    output: {
      schema: OUTPUT_SCHEMA,
      render: (_args, value) => [{ type: 'text', text: toolValueContent(value) }],
    },
    async execute(args, _exec): Promise<ToolValue> {
      const target = await resolveMutable(roots, args.file_path, false)
      const raw = Buffer.from(args.content, 'utf8')
      if (raw.byteLength > MAX_SOURCE_BYTES) throw new Error(`write content exceeds ${MAX_SOURCE_BYTES} bytes`)
      let operation: 'create' | 'update' = 'create'
      try {
        const before = await lstat(target.absolute)
        if (before.isSymbolicLink() || !before.isFile()) throw new Error('Program.cpp must be a regular non-symlink file')
        operation = 'update'
      } catch (error: unknown) {
        if ((error as { code?: unknown }).code !== 'ENOENT') throw error
      }
      await atomicWrite(target.absolute, raw)
      const digest = sha256(raw)
      return {
        path: target.logical,
        operation,
        bytesWritten: raw.byteLength,
        sha256: digest,
        content: `${operation === 'create' ? 'Created' : 'Updated'} Program.cpp (${raw.byteLength} bytes, sha256 ${digest}).`,
      }
    },
  }))

  ctx.tools.register(defineTool({
    name: 'edit',
    description: 'Replace literal text in Program.cpp. By default old_string must occur exactly once; set replace_all=true to replace every occurrence.',
    parameters: {
      file_path: { type: 'string', required: true, description: 'Must be exactly Program.cpp.' },
      old_string: { type: 'string', required: true, description: 'Non-empty exact text to replace.' },
      new_string: { type: 'string', required: true, description: 'Exact replacement; may be empty.' },
      replace_all: { type: 'boolean', description: 'Replace every occurrence when true; defaults to false.' },
    },
    output: {
      schema: OUTPUT_SCHEMA,
      render: (_args, value) => [{ type: 'text', text: toolValueContent(value) }],
    },
    async execute(args, _exec): Promise<ToolValue> {
      if (args.old_string.length === 0) throw new Error('old_string must be non-empty')
      if (args.old_string === args.new_string) throw new Error('old_string and new_string must differ')
      const target = await resolveMutable(roots, args.file_path, true)
      const before = await readUtf8File(target.absolute, MAX_SOURCE_BYTES)
      const count = before.text.split(args.old_string).length - 1
      if (count === 0) throw new Error('old_string was not found in Program.cpp')
      if (args.replace_all !== true && count !== 1) {
        throw new Error(`old_string must match exactly once in Program.cpp unless replace_all=true; found ${count}`)
      }
      const after = args.replace_all === true
        ? before.text.split(args.old_string).join(args.new_string)
        : before.text.replace(args.old_string, args.new_string)
      const raw = Buffer.from(after, 'utf8')
      if (raw.byteLength > MAX_SOURCE_BYTES) throw new Error(`edited Program.cpp exceeds ${MAX_SOURCE_BYTES} bytes`)
      await atomicWrite(target.absolute, raw)
      const beforeSha = sha256(before.raw)
      const afterSha = sha256(raw)
      const replacements = args.replace_all === true ? count : 1
      return {
        path: target.logical,
        replacements,
        bytesWritten: raw.byteLength,
        beforeSha256: beforeSha,
        afterSha256: afterSha,
        content: `Updated Program.cpp with ${replacements} exact replacement${replacements === 1 ? '' : 's'} (sha256 ${beforeSha} -> ${afterSha}).`,
      }
    },
  }))

  ctx.tools.register(defineTool({
    name: 'wmx3_submit',
    description: process.env.M2_SUBMISSION_SEMANTIC_REPAIR === '1'
      ? 'Submit the exact Program.cpp bytes for WMX3 compilation, execution and independent task acceptance. Takes no arguments. Repairable build, runtime or semantic failures return feedback for repair in the same Turn and share the original step/submission budget. Success requires passing task acceptance; success or terminal failure ends the task.'
      : 'Submit the exact bytes of the real Program.cpp to WMX3. Takes no arguments. A repairable WMX3 failure is returned as tool feedback; success or a terminal failure ends the task.',
    parameters: {},
    output: {
      schema: OUTPUT_SCHEMA,
      render: (_args, value) => [{ type: 'text', text: toolValueContent(value) }],
    },
    async execute(_args, exec): Promise<ToolValue> {
      const state = stateFor(states, exec.agent)
      const target = await resolveMutable(roots, PROGRAM_PATH, true)
      const source = await readUtf8File(target.absolute, MAX_SOURCE_BYTES)
      const result = await invokeWmx3Bridge(roots, exec, sha256(source.raw))
      if (result.status === 'success' || result.status === 'terminal_failure') {
        state.terminalWmx3Result = true
        exec.concludeTurn()
      }
      return result
    },
  }))

  ctx.on('agent/turn-stopping', async ({ agent, turn }) => {
    const state = stateFor(states, agent)
    if (state.terminalWmx3Result) return
    const assistant = latestAssistant(agent, turn)
    const text = visibleAssistantText(assistant)
    const detail = text.trim() === 'SUBMIT'
      ? 'Text SUBMIT is obsolete.'
      : 'Ordinary Assistant text does not complete this task.'
    agent.steer(protocolMessage(
      `${detail} Continue with grep/vector_search/read/write/edit as needed, then call the native wmx3_submit tool when ready.`,
    ))
  })
}
