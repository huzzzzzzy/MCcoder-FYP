/** Shared native vector_search registration and authenticated bridge client. */
import { isAbsolute, posix } from 'node:path'

export interface VectorSearchRoots {
  vectorSearchUrl: string
  vectorSearchToken: string
}

type Roots = VectorSearchRoots
type JsonValue = null | boolean | number | string | JsonValue[] | { [key: string]: JsonValue }
type ToolValue = Record<string, JsonValue> & { content: string }
interface ToolRunContext { callId: string; signal: AbortSignal }

const DOC_PATHS = [
  'wmx3_kb/grep_docs/api',
  'wmx3_kb/grep_docs/guide',
  'SampleCode/WMX3API_MCEval_Samplecodes_cpp.txt',
] as const
const VECTOR_COLLECTIONS = ['all', 'api_symbols', 'guides', 'samples'] as const
const VECTOR_DEFAULT_TOP_K = 5
const VECTOR_MAX_TOP_K = 8
const VECTOR_MAX_QUERY_CHARS = 2_000
const VECTOR_TIMEOUT_MS = 75_000
const VECTOR_INLINE_MAX_BYTES = 60_000
const OUTPUT_SCHEMA = { type: 'object', additionalProperties: true } as const

function normalizeLogicalPath(value: string): string {
  const normalized = value.replaceAll('\\', '/')
  if (value.trim().length === 0 || posix.isAbsolute(normalized)
    || isAbsolute(value) || /^[A-Za-z]:\//.test(normalized)) {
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

function toolValueContent(value: unknown): string {
  if (typeof value !== 'object' || value === null) return String(value)
  const content = (value as { content?: unknown }).content
  return typeof content === 'string' ? content : JSON.stringify(value)
}

function isVectorCollection(value: unknown): value is typeof VECTOR_COLLECTIONS[number] {
  return typeof value === 'string'
    && (VECTOR_COLLECTIONS as readonly string[]).includes(value)
}

function vectorResultRecord(value: unknown, label: string): Record<string, unknown> {
  if (typeof value !== 'object' || value === null || Array.isArray(value)) {
    throw new Error(`Vector-search bridge returned an invalid ${label}`)
  }
  return value as Record<string, unknown>
}

function vectorResultLine(value: unknown, label: string): number | null {
  if (value === null) return null
  if (!Number.isInteger(value) || Number(value) < 1) {
    throw new Error(`Vector-search bridge returned an invalid ${label}`)
  }
  return Number(value)
}

function vectorSearchContent(
  query: string,
  hits: Array<{
    rank: number
    id: string
    collectionKey: string
    distance: number
    readPath: string
    startLine: number | null
    endLine: number | null
    excerpt: string
    excerptTruncated: boolean
  }>,
): string {
  if (hits.length === 0) return `No vector results found for: ${query}`
  const sections = hits.map((hit) => {
    const lineRange = hit.startLine === null
      ? hit.readPath
      : `${hit.readPath}:${hit.startLine}${hit.endLine === null ? '' : `-${hit.endLine}`}`
    return [
      `[${hit.rank}] ${hit.collectionKey} | cosine distance ${hit.distance.toFixed(6)}`,
      `Source: ${lineRange}`,
      `Vector ID: ${hit.id}`,
      '<content>',
      hit.excerpt,
      '</content>',
      ...(hit.excerptTruncated
        ? [`Excerpt truncated; call read on ${hit.readPath}${hit.startLine === null ? '' : ` with offset ${hit.startLine}`}.`]
        : []),
    ].join('\n')
  })
  return boundedText(
    `Found ${hits.length} vector result${hits.length === 1 ? '' : 's'} for: ${query}\n\n${sections.join('\n\n')}`,
    VECTOR_INLINE_MAX_BYTES,
  )
}

function parseVectorSearchResponse(
  raw: string,
  expectedRequestId: string,
  expectedQuery: string,
  expectedCollection: string,
  expectedTopK: number,
): ToolValue {
  let payload: Record<string, unknown>
  try {
    payload = vectorResultRecord(JSON.parse(raw) as unknown, 'JSON object')
  } catch (error: unknown) {
    throw new Error(`Vector-search bridge returned invalid JSON: ${String(error)}`)
  }
  if (payload.schema_version !== 1) {
    throw new Error('Vector-search bridge returned an unsupported schema version')
  }
  if (payload.request_id !== expectedRequestId) {
    throw new Error('Vector-search bridge returned a mismatched request_id')
  }
  if (payload.query !== expectedQuery) {
    throw new Error('Vector-search bridge returned a mismatched query')
  }
  if (payload.collection !== expectedCollection) {
    throw new Error('Vector-search bridge returned a mismatched collection')
  }
  if (payload.top_k !== expectedTopK) {
    throw new Error('Vector-search bridge returned a mismatched top_k')
  }
  if (!Array.isArray(payload.searched_collections)
    || payload.searched_collections.length < 1
    || payload.searched_collections.some(value => !isVectorCollection(value) || value === 'all')) {
    throw new Error('Vector-search bridge returned invalid searched_collections')
  }
  const searchedCollections = payload.searched_collections as string[]
  if (expectedCollection === 'all') {
    const expected = VECTOR_COLLECTIONS.filter(value => value !== 'all')
    if (searchedCollections.length !== expected.length
      || expected.some(value => !searchedCollections.includes(value))) {
      throw new Error('Vector-search bridge omitted a requested collection')
    }
  } else if (searchedCollections.length !== 1 || searchedCollections[0] !== expectedCollection) {
    throw new Error('Vector-search bridge searched an unexpected collection')
  }
  if (!Array.isArray(payload.hits) || payload.hits.length > Number(payload.top_k)) {
    throw new Error('Vector-search bridge returned an invalid hits array')
  }
  const hits = payload.hits.map((value, index) => {
    const hit = vectorResultRecord(value, `hit ${index + 1}`)
    const rank = hit.rank
    const distance = hit.distance
    if (rank !== index + 1) {
      throw new Error('Vector-search bridge returned non-contiguous ranks')
    }
    if (typeof hit.id !== 'string' || hit.id.length === 0) {
      throw new Error('Vector-search bridge returned an invalid vector ID')
    }
    if (!isVectorCollection(hit.collection_key) || hit.collection_key === 'all') {
      throw new Error('Vector-search bridge returned an invalid hit collection')
    }
    if (!searchedCollections.includes(hit.collection_key)) {
      throw new Error('Vector-search bridge returned a hit from an unsearched collection')
    }
    if (typeof distance !== 'number' || !Number.isFinite(distance)) {
      throw new Error('Vector-search bridge returned an invalid distance')
    }
    if (typeof hit.read_path !== 'string') {
      throw new Error('Vector-search bridge returned an invalid read_path')
    }
    let readPath: string
    try {
      readPath = normalizeLogicalPath(hit.read_path)
    } catch (error: unknown) {
      throw new Error(`Vector-search bridge returned an unsafe read_path: ${String(error)}`)
    }
    if (!isDocPath(readPath)) {
      throw new Error('Vector-search bridge returned a read_path outside experiment documentation')
    }
    const startLine = vectorResultLine(hit.start_line, 'start_line')
    const endLine = vectorResultLine(hit.end_line, 'end_line')
    if (startLine !== null && endLine !== null && endLine < startLine) {
      throw new Error('Vector-search bridge returned a reversed line range')
    }
    if (typeof hit.excerpt !== 'string' || hit.excerpt.length === 0) {
      throw new Error('Vector-search bridge returned an empty excerpt')
    }
    if (typeof hit.excerpt_truncated !== 'boolean') {
      throw new Error('Vector-search bridge returned invalid excerpt_truncated')
    }
    const metadata = vectorResultRecord(hit.metadata, 'hit metadata') as Record<string, JsonValue>
    if (metadata.collection_key !== hit.collection_key) {
      throw new Error('Vector-search bridge returned mismatched hit metadata')
    }
    return {
      rank,
      id: hit.id,
      collectionKey: hit.collection_key,
      collection_key: hit.collection_key,
      distance,
      readPath,
      read_path: readPath,
      startLine,
      start_line: startLine,
      endLine,
      end_line: endLine,
      excerpt: hit.excerpt,
      excerptTruncated: hit.excerpt_truncated,
      excerpt_truncated: hit.excerpt_truncated,
      metadata,
    }
  })
  const content = vectorSearchContent(payload.query, hits)
  return {
    schema_version: 1,
    request_id: expectedRequestId,
    query: payload.query,
    collection: payload.collection,
    top_k: Number(payload.top_k),
    searched_collections: payload.searched_collections as JsonValue[],
    hits: hits.map(hit => ({
      rank: hit.rank,
      id: hit.id,
      collection_key: hit.collection_key,
      distance: hit.distance,
      read_path: hit.read_path,
      start_line: hit.start_line,
      end_line: hit.end_line,
      excerpt: hit.excerpt,
      excerpt_truncated: hit.excerpt_truncated,
      metadata: hit.metadata,
    })),
    content,
  }
}

async function invokeVectorSearchBridge(
  roots: Roots,
  exec: ToolRunContext,
  query: string,
  collection: string,
  topK: number,
): Promise<ToolValue> {
  const requestId = String(exec.callId)
  const body = JSON.stringify({
    schema_version: 1,
    request_id: requestId,
    query,
    collection,
    top_k: topK,
  })
  const timeout = AbortSignal.timeout(VECTOR_TIMEOUT_MS)
  const signal = AbortSignal.any([exec.signal, timeout])
  let lastNetworkError: unknown
  for (let requestIndex = 0; requestIndex < 2; requestIndex += 1) {
    let response: Response
    try {
      response = await fetch(roots.vectorSearchUrl, {
        method: 'POST',
        headers: {
          authorization: `Bearer ${roots.vectorSearchToken}`,
          'content-type': 'application/json',
        },
        body,
        signal,
      })
    } catch (error: unknown) {
      if (signal.aborted) throw error
      lastNetworkError = error
      if (requestIndex === 0) continue
      throw new Error(`Vector-search bridge request failed after an idempotent retry: ${String(error)}`)
    }
    let responseText: string
    try {
      responseText = await response.text()
    } catch (error: unknown) {
      if (signal.aborted) throw error
      lastNetworkError = error
      if (requestIndex === 0) continue
      throw new Error(`Vector-search bridge response was lost after an idempotent retry: ${String(error)}`)
    }
    if (!response.ok) {
      throw new Error(
        `Vector-search bridge HTTP ${response.status}: ${boundedText(responseText, 8_192)}`,
      )
    }
    return parseVectorSearchResponse(
      responseText,
      requestId,
      query,
      collection,
      topK,
    )
  }
  throw new Error(`Vector-search bridge request failed: ${String(lastNetworkError)}`)
}


/** Register the same native tool in any experiment's Cordis registry. */
export function registerVectorSearchTool<T>(
  register: (tool: T) => unknown,
  define: (spec: any) => T,
  roots: VectorSearchRoots,
): void {
  register(define({
    name: 'vector_search',
    description: 'Semantically search the published WMX3 API Markdown, Guide, and C++ SampleCode vector collections. Results include bounded excerpts and read-compatible source locations.',
    parameters: {
      query: { type: 'string', required: true, description: `Non-empty semantic query of at most ${VECTOR_MAX_QUERY_CHARS} characters.` },
      collection: { type: 'string', enum: [...VECTOR_COLLECTIONS], description: 'Optional collection filter; defaults to all.' },
      top_k: { type: 'integer', description: `Number of ranked results; defaults to ${VECTOR_DEFAULT_TOP_K} and cannot exceed ${VECTOR_MAX_TOP_K}.` },
    },
    output: {
      schema: OUTPUT_SCHEMA,
      render: (_args: unknown, value: unknown) => [{ type: 'text', text: toolValueContent(value) }],
    },
    async execute(args: { query: string; collection?: string; top_k?: number }, exec: ToolRunContext): Promise<ToolValue> {
      const query = args.query.trim()
      if (query.length === 0) throw new Error('query must be non-empty')
      if (query.length > VECTOR_MAX_QUERY_CHARS) {
        throw new Error(`query exceeds ${VECTOR_MAX_QUERY_CHARS} characters`)
      }
      const collection = args.collection ?? 'all'
      const topK = args.top_k ?? VECTOR_DEFAULT_TOP_K
      if (!Number.isInteger(topK) || topK < 1 || topK > VECTOR_MAX_TOP_K) {
        throw new Error(`top_k must be an integer in 1..${VECTOR_MAX_TOP_K}`)
      }
      return invokeVectorSearchBridge(roots, exec, query, collection, topK)
    },
  }))
}
