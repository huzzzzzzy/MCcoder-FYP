# API Buffer 完成判断与释放

Reference edition: sdk37-compat-r2
Compatibility status: evidence_backed_usage
TOC: Project compatibility > SDK 3.7

本页根据训练阶段成功程序整理，示例为参数化片段，调用方检查返回值并处理资源释放。
本轮验证为静态检查，执行依据见 `_meta/evidence.json`。

生命周期为创建、开始录制、录入调用、结束录制、执行、确认完成、Halt、释放。
每一步检查返回码，并按成功阶段维护资源状态。
`EndRecordBufferChannel()` 结束录制后才能 Execute。

```cpp
// buffer and channel are supplied by the caller.
wmx3Api::ApiBufferStatus status{};
int result = buffer.GetStatus(channel, &status);
// Evaluate only after result == 0. Poll with a finite deadline.
bool blocksFinished = status.errorCount == 0 &&
    status.blockCount > 0 &&
    status.remainingBlockCount == 0 &&
    status.execBlockCount >= status.blockCount;
```

在有限时间内轮询并处理 `errorCount`。同时确认所需轴的运动与目标状态。
初始 Idle 和初始 0 个已执行块均可能早于实际执行。
完成检查后先成功 `Halt(channel)`，再 `FreeApiBuffer(channel)`。
异常路径按录制、执行、已创建等阶段处理，所有释放操作保留错误信息。

已有任务直接 Free 时出现过 295。65536 字节分配出现过 1580，同一任务改用
3 MiB 后成功。容量由录制内容和环境决定，分配失败应明确返回。
