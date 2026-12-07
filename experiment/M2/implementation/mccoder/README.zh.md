# M2 MCCoder 实验

目录整理：定义、配置和提示位于 `experiment/baselines/harness_agent`；实现位于 `experiment/M2/implementation/mccoder`。当前目录中的资源链接保留相对路径兼容。

[English](README.md) | 中文


Python 评测入口、桥接、实验逻辑和独立工具脚本统一位于 `mccoder/src/`。

模型仅能看到六个原生 Harness 工具：`grep`、`vector_search`、`read`、`write`、`edit` 和 `wmx3_submit`。检索和源码读取都是可选步骤。新任务在一个 Harness Session、一个 Harness Turn 中按以下流程运行：

```text
可选 Grep/Vector search/Read -> Write/Edit -> wmx3_submit -> Python global FIFO -> WMX3
                                                ^                         |
                                                |-- repairable result ----|
```

一个模型 Step 可以包含多个 Tool Call。Harness 接受全部调用，并通过 `maxParallelToolCalls: 1` 按模型返回顺序串行执行；每个调用都保留各自配对的 Tool Call/Result ID。

`grep` 和 `vector_search` 都是可选检索方式；修改或提交代码前，不强制执行检索或 `read`。`vector_search` 接收非空 `query`、可选 `collection`（`all`、`api_symbols`、`guides` 或 `samples`），以及取值范围为 1 到 8、默认值为 5 的可选 `top_k`。它使用 `text-embedding-3-large` 对查询进行 Embedding，按余弦距离合并所选 Chroma 集合，并返回有界摘录以及可直接传给 `read` 的路径和行偏移量。

每个任务通过独立且带认证的本机 bridge 提供 `vector_search`。该 bridge 在第一次调用时才打开已发布数据库，并校验 manifest、集合元数据、记录数、Embedding 模型和源文件哈希；它还按 Tool Call ID 缓存已完成请求，避免 HTTP 响应丢失后重复发起付费 Embedding 请求。数据库缺失、manifest 不兼容、源文件变化或缺少 manifest 所记录供应商的凭据都会成为原生工具错误；`grep` 仍可用于本地精确检索。

`wmx3_submit` 不接收模型提供的代码参数。与 M2 一样，TypeScript 工具读取真实 `Program.cpp`，再以 Tool Call ID 作为幂等键访问每任务独立、带认证的本机 bridge。Python 独立读取同一份普通 UTF-8 文件，只有这份真实字节会发送到 WMX3；不会额外执行固定模板校验，不要求模型事先修改文件，也不要求 `wmx3_submit` 是当前 Step 的最后一个 Tool Call。可修复的构建或运行失败直接作为原生 `ToolResultBlock` 返回，Agent 在同一个 Turn 内修改并再次提交；成功或终态失败会在 Tool Result 持久化后结束 Turn。

## 运行

M2 的 LLM provider 路由集中在 `experiment/shared/userlib/llm_api.py`。Embedding 集中在 `experiment/shared/userlib/embedding_api.py`，使用 OpenAI-compatible 路线，模型为 `text-embedding-3-large`。下面是从 v4 项目根目录运行 DeepSeek 官方线路的示例：

```bash
conda run -n test-2 --no-capture-output \
python -u eval_test.py \
--agent m2 \
--llm-provider deepseek \
--model-name deepseek-v4-flash \
--start-id 1 \
--end-id 2 \
--sample-size 0 \
--workers 1
```

M2 不是版本化实验，因此不要传入 `--experiment-version`。

使用 `--max-steps N` 可以仅为当前 M2 运行覆盖 `config.json` 中的 `max_tool_rounds_per_candidate`，命令行值优先且不会改写配置文件。与 `--continue` 同时使用时，该值表示 Session 的累计目标：已有 24 Step 的 Session 使用 `--max-steps 48` 续跑时，最多再获得 24 Step。

新日志写入：

```text
runs/baselines/harness_agent/default/{model}-M2/taskN/
```

日志根目录也可能包含 `*-M2-Harness` 目录。这些目录作为评测记录保留，新的 M2 运行不会写入其中。每个任务保存未压缩的 Harness Session JSONL、host 执行事件日志、`Program.cpp`、WMX3 产物、执行报告和终态 marker。`--resume` 会跳过已有终态的任务；未完成任务的目录会被清空并从头运行。

`--continue` 是独立的 M2 专用入口，只处理最新 Turn 因旧 Step 上限而以 `blocked` 结束的失败 Session。它保留原任务目录，使用相同 Session ID 执行冷恢复，恢复成功的 Grep 或向量检索证据以及已经完成的 WMX3 失败记录，并开启下一个 Turn。成功任务和无法安全续跑的失败任务都不会被修改。`max_tool_rounds_per_candidate` 表示整个 Session 的累计目标：已有 12 Step 的 Session 在配置值为 24 时最多再获得 12 Step。

```bash
conda run -n test-2 --no-capture-output \
python -u eval_test.py \
--agent m2 \
--llm-provider deepseek \
--model-name deepseek-v4-flash \
--sample-size 0 \
--workers 4 \
--continue
```

## 知识库

M2–M4、M6–M8 使用相同的 API Markdown、Guide Markdown 和 C++ SampleCode 快照，SampleCode 已统一包含完整的 WMX3 原生执行日志示例。Runtime Grep 仍读取各实验本地文档，向量检索统一读取同一个已发布数据库。CHM 及其他复制材料用于保留来源信息，不会作为 Agent 的检索内容。

## 构建向量数据库

`build_vector_database.py` 会写入一个 Chroma 数据库，其中包含独立的 `api_symbols`、`guides` 和 `samples` 集合。当 Embedding 输入不超过 7,300 tokens 时，每个 API 或 Guide Markdown 文件都保持为一份完整文档；更长的文件使用受 token 上限约束的窗口，相邻分片重叠 300 个字符。该阈值在 Embedding endpoint 的 8,191-token 输入上限以下留出余量。SampleCode 使用与 M1 相同的结构感知 `load_sample_chunks` 解析器和 `text-embedding-3-large` 客户端。dry-run 报告会在付费构建前列出每个被拆分文件、原始 token 数和生成的分片数。

真实构建需要设置 `COMPAT_API_KEY` 和 `COMPAT_BASE_URL`。使用以下命令检查全部语料数量和 token 警告，不调用 Embedding API：

```bash
conda run -n agent-docs python \
experiment/M2/implementation/mccoder/src/build_vector_database.py \
--dry-run
```

构建并验证数据库：

```bash
conda run -n agent-docs python \
experiment/M2/implementation/mccoder/src/build_vector_database.py
```

默认输出位置统一为 `datasets/knowledge/wmx3/wmx3_knowledge/`。持久化名称全部与实验编号无关：`wmx3_samples`、`wmx3_api_symbols`、`wmx3_guides`、`wmx3_vector_sources` 和 `wmx3_vector_database_manifest`。M2–M4、M6–M8 都读取该路径，因此语料或 Embedding 配置变化后，只需选择其中一个实验的构建脚本执行一次。构建过程使用同级临时目录，只有三个集合及检索冒烟测试全部成功后才会发布。

## 测试

```bash
cd experiment/M2/implementation/mccoder/runtime
../../deepseek-harness/node_modules/.bin/tsc --project tsconfig.json
../../deepseek-harness/node_modules/.bin/vitest run --config vitest.config.ts
```

```bash
conda run -n test-2 pytest -q experiment/M2/implementation/mccoder/test
```

真实 JSON-RPC 集成测试使用本地 mock DeepSeek 兼容 SSE endpoint，并启动实际的 M2 Node runtime。只有存在 `DEEPSEEK_API_KEY` 时才运行官方 provider smoke test。
