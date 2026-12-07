import { defineConfig } from '../../../../shared/deepseek_harness/harness_agent/node_modules/.pnpm/vitest@4.1.8_@opentelemetry+api@1.9.1_@types+node@22.20.0_@vitest+coverage-v8@4.1.8_jsd_ccd1ec035cc314a667b9ab6bc902bf8c/node_modules/vitest/dist/config.js'

export default defineConfig({
  test: {
    include: ['test/**/*.spec.ts'],
    fileParallelism: false,
    sequence: { concurrent: false },
  },
})
