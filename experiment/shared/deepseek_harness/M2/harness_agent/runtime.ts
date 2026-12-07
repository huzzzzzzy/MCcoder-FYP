/** Single MCCoder JSON-RPC entry; no profiles, UI or alternate app bins. */
import { existsSync } from 'node:fs'
import { dirname, isAbsolute, resolve } from 'node:path'
import { pathToFileURL } from 'node:url'
import { Context } from '@deepseek-ai/cordis'
import type { FiberState } from '@deepseek-ai/cordis'
// Cordis publishes FiberState as a declaration-only const enum in built modules.
const ACTIVE_STATE = 2 as FiberState.ACTIVE
import Loader from '@deepseek-ai/cordis-plugin-loader'
import Include from '@deepseek-ai/cordis-plugin-include'
import Group from '@deepseek-ai/cordis-plugin-group'

let ctx: Context | undefined
let exitTask: Promise<void> | undefined
function stop(code: number): Promise<void> {
  return exitTask ??= (async () => {
    try { await ctx?.fiber.dispose() } finally { process.exit(code) }
  })()
}
process.on('unhandledRejection', error => {
  process.stderr.write(`mccoder-jsonrpc: ${error instanceof Error ? error.stack : String(error)}\n`)
  void stop(1)
})
try {
  const requested = process.env.DSH_CORDIS_CONFIG || process.argv[2]
  if (!requested || !existsSync(resolve(requested))) {
    throw new Error('An existing cordis.yml config is required')
  }
  const config = resolve(requested)
  ctx = new Context()
  ctx.baseUrl = pathToFileURL(dirname(config)).href + '/'
  await ctx.plugin(Loader)
  ctx.loader.builtins.include = class RuntimeInclude extends Include {
    override import(name: string, stack?: () => string[]): unknown {
      const specifier = isAbsolute(name) ? pathToFileURL(name).href : name
      if (name.startsWith('.') || name.startsWith('cordis:')) return super.import(specifier, stack)
      return import(specifier)
    }
  }
  ctx.loader.builtins.group = Group
  await ctx.loader.create({ id: 'include', name: 'cordis:include',
    config: { path: pathToFileURL(config).href } })
  await ctx.get('loader')?.await()
  for (const entry of ctx.get('loader')?.entries() ?? []) {
    if (entry.disabled) continue
    if (entry.error) throw new Error(`Cannot load ${entry.options.name}: ${String(entry.error)}`)
    if (!entry.fiber || entry.fiber.state !== ACTIVE_STATE) {
      throw new Error(`Plugin ${entry.options.name} did not activate`)
    }
  }
  process.stdin.on('end', () => { void stop(0) })
  process.on('SIGTERM', () => { void stop(0) })
  process.on('SIGINT', () => { void stop(130) })
} catch (error) {
  process.stderr.write(`mccoder-jsonrpc: ${error instanceof Error ? error.stack : String(error)}\n`)
  await stop(1)
}
