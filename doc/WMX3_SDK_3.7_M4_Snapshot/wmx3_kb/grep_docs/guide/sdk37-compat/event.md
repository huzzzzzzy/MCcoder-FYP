# 事件选项与动作完成

Reference edition: sdk37-compat-r2
Compatibility status: evidence_backed_usage
TOC: Project compatibility > SDK 3.7

本页根据训练阶段成功程序整理，示例为参数化片段，调用方检查返回值并处理资源释放。
本轮验证为静态检查，执行依据见 `_meta/evidence.json`。

事件行为选项由 `EventOption` 经 `SetEvent` 传入。
运动动作参数结构只配置运动本身。一次激活后保留定义、最后主动删除的用法如下。

```cpp
// events, input, output and requestedId are supplied by the caller.
// input and output have already been configured.
wmx3Api::EventOption option{};
option.enable = false;
option.singleShot = false;
option.disableAfterActivate = true;
int eventId = requestedId;
int result = events.SetEvent(
    &eventId, &input, &output, requestedId, &option);
// Check SetEvent, then enable the returned eventId.
// Check events.EnableEvent(eventId, 1).
// Wait for the required action and state with a finite deadline.
// Check events.RemoveEvent(eventId) during owned-resource cleanup.
```

`singleShot` 的事件定义可在触发后被删除。事件消失本身不能证明动作完成。
使用执行状态、目标和日志确认动作。IO 输入源应区分 Output 与 Input。
按需求选择事件生命周期，动作完成和事件移除分别记录。
