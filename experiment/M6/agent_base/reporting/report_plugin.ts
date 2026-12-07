import { execFile } from 'node:child_process'
import { fileURLToPath } from 'node:url'
import type { Context } from '../harness_agent/vendor/cordis/lib/types/index.js'
import type { ParameterSchemaSpec } from '../harness_agent/packages/core/tools/lib/types/index.js'
// @ts-expect-error The runtime bundle places its declarations in lib/types.
import { defineTool as bundleDefineTool } from '../harness_agent/packages/core/tools/lib/index.js'

const defineTool = bundleDefineTool as typeof import('../harness_agent/packages/core/tools/lib/types/index.js').defineTool

export const name = 'm6-report-tools'
export const inject = ['tools']

const m6Root = fileURLToPath(new URL('../../', import.meta.url))
const taskParameters = {
  run: { type: 'string', required: true, description: 'Run label supplied by the user.' },
  task_id: { type: 'integer', required: true, description: 'Positive task ID from this run.' },
} as const

export function apply(ctx: Context): void {
  const python = process.env.M6_REPORT_PYTHON
  const config = JSON.parse(process.env.M6_REPORT_INPUTS ?? 'null')
  if (!python || !config) throw new Error('Start this plugin through the M6 report agent launcher')
  if (process.env.M6_REPORT_MAX_STEPS) {
    const maxSteps = Number(process.env.M6_REPORT_MAX_STEPS)
    ctx.on('agent/pre-step', async ({ step }, next) => {
      if (step > maxSteps) return { kind: 'reject' }
      return next()
    })
  }

  function register(tool: string, description: string, parameters: ParameterSchemaSpec): void {
    ctx.tools.register(defineTool({
      name: tool,
      description,
      parameters,
      output: {
        schema: { type: 'string' },
        render: (_args, value) => [{ type: 'text', text: value }],
      },
      execute(args, execution): Promise<string> {
        const payload = JSON.stringify({ config, operation: tool, arguments: args })
        if (Buffer.byteLength(payload) > 96 * 1024) throw new Error('Report tool request is too large')
        return new Promise((resolve, reject) => {
          const child = execFile(python!, ['-B', '-m', 'agent_base.reporting.tools'], {
            cwd: m6Root,
            env: {
              PATH: process.env.PATH,
              MPLBACKEND: 'Agg',
              MPLCONFIGDIR: process.env.MPLCONFIGDIR,
              PYTHONIOENCODING: 'utf-8',
            },
            signal: execution.signal,
            timeout: 120_000,
            maxBuffer: 128 * 1024,
          }, (error, stdout, stderr) => {
            if (error) reject(new Error(stderr.trim().slice(-1500) || `${tool} could not finish`))
            else resolve(stdout.trim())
          })
          child.stdin?.on('error', reject)
          child.stdin?.end(payload)
        })
      },
    }))
  }

  register('write_workspace_file', 'Save source code or other UTF-8 text in this run’s workspace. The path is relative to workspace/.', {
    path: { type: 'string', required: true },
    content: { type: 'string', required: true },
    overwrite: { type: 'boolean', description: 'Set to true to revise a file in this workspace.' },
  })
  register('read_workspace_file', 'Read the start of a UTF-8 text file in this run’s workspace.', {
    path: { type: 'string', required: true },
  })
  if (config.sdk_docs) return

  register('compare_runs', 'Calculate matched-task outcome counts and save comparison evidence. Unknowns and insufficient evidence are counted separately.', {})
  register('get_task_evidence', 'Read one task instruction, outcomes, review excerpts, and the columns and endpoints available in the saved reference and candidate traces. Use this to choose task-specific plots.', taskParameters)
  register('plot_trace', 'Render a PNG from saved WMX3 logs. It explicitly labels which reference and candidate series are available.', {
    ...taskParameters,
    signal: { type: 'string', description: 'Optional exact log column, such as CMDPOS1 or out_0.0. By default plots up to four command-position signals, or IO signals when unavailable.' },
    x_signal: { type: 'string', description: 'Optional exact log column for the horizontal axis. Pair CMDPOS1 with signal CMDPOS2 to show a two-axis path. If omitted, the horizontal axis is the cycle offset.' },
    signals: { type: 'array', items: { type: 'string' }, description: 'Choose up to four distinct logged columns for a shared cycle axis. Use it to plot task-relevant command positions and I/O together, without signal or x_signal.' },
  })
  register('plot_comparison', 'Plot recorded outcome counts or percentages across matched runs. Saves a PNG, a reproducible Python script, and its input data. Cite the returned evidence ID to embed the chart.', {
    metric: { type: 'string', enum: ['build', 'execution', 'semantic_review'], required: true },
    unit: { type: 'string', enum: ['count', 'percent'] },
  })
  register('render_report', 'Save the Markdown report with cited evidence. Single-task reports also produce a one-page PDF.', {
    title: { type: 'string', required: true },
    findings: {
      type: 'array',
      required: true,
      items: {
        type: 'object',
        additionalProperties: false,
        properties: {
          text: { type: 'string', required: true },
          evidence_ids: { type: 'array', items: { type: 'string' }, required: true },
        },
      },
    },
    primary_figure_id: { type: 'string', description: 'Evidence ID of the cited candidate trajectory that best supports the single-task PDF.' },
    workspace_files: {
      type: 'array',
      items: { type: 'string' },
      description: 'Workspace-relative paths of additional deliverables. An artifact-only report may use an empty findings array.',
    },
  })
}
