# 使用这个知识库

这个文件夹现在包含完整的本地知识库包：HTML 展示、SQLite/JSON 关系图、原文副本、已有向量快照，以及给 Agent 使用的工具入口。

- **看图**：打开 `index.html`。
- **本地查询**：使用 `cli.py`；默认关键词检索，不调用模型。
- **其他 Agent 接入**：使用 `mcp_server.py`，配置例子在 `mcp_config.example.json`。
- **M4 接入**：在项目根目录执行下面的 `source`，再按原来的方式启动 M4。这里只启用知识库连接，不会自动开始实验。

```bash
conda activate test-2
source docs/wmx3_knowledge_graph/enable_m4.sh

python docs/wmx3_knowledge_graph/cli.py search "StartPos" --kind api
python docs/wmx3_knowledge_graph/cli.py expand "kb:topic:motion" --relation CONTAINS --direction out --limit 8
python docs/wmx3_knowledge_graph/cli.py read "kb:document:api/Motion/StartPos.md" --limit 80
```

原有 2,074 条文档向量直接复用，没有重新嵌入文档。语义检索时只为查询文字生成向量；关键词检索、图展开和原文读取可以完全离线使用。

22 个功能节点用于组织 1,906 页文档和 158 个示例。一个资源只保存一个节点，跨功能引用通过关系连接。原始文件和来源位置保留。

M4 的经验库、持续学习、执行与验收仍由原来的代码管理。这是静态文档知识库，不把未经审核的经验混入文档。接入参数及数据快照会记录在新任务身份中；已有实验结果不改写。

详细目录、分页参数、重建方式和环境依赖见 [README.md](README.md)。
