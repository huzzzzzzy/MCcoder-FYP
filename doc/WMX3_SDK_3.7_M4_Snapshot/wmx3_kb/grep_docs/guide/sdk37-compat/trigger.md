# TriggerEvents 触发运动与覆盖就绪

Reference edition: sdk37-compat-r2
Compatibility status: evidence_backed_usage
TOC: Project compatibility > SDK 3.7

本页根据训练阶段成功程序整理，示例为参数化片段，调用方检查返回值并处理资源释放。
本轮验证为静态检查，执行依据见 `_meta/evidence.json`。

当前项目使用 `Motion::PosCommand` 与 `TriggerEvents` 绑定触发条件。
配置目标、profile 和轴号后，再提交触发运动。以下为参数化调用片段。

```cpp
// command is a fully configured Motion::PosCommand.
// core, sourceAxis, delayMs and timeoutMs are supplied by the caller.
wmx3Api::TriggerEvents events{};
events.numEvents = 1;
wmx3Api::TriggerEvent& event = events.event[0];
event.inputFunction = wmx3Api::TriggerEventInputFunction::CompletedTime;
event.input.completedTime.axis = sourceAxis;
event.input.completedTime.invert = 0;
event.input.completedTime.timeMilliseconds = delayMs;
event.outputFunction = wmx3Api::TriggerEventOutputFunction::TriggerMotion;
event.output.triggerMotion.reserved = 0;
int result = core.motion->StartPos(&command, &events);
```

排队多个 triggered override 时，每次检查提交返回值，在提交下一条前等待
`MotionStartedOverrideReady`，最后一条完成后再等待运动结束。

```cpp
wmx3Api::Motion::WaitCondition ready{};
ready.waitConditionType =
    wmx3Api::Motion::WaitConditionType::MotionStartedOverrideReady;
ready.axisCount = 1;
ready.axis[0] = command.axis;
int result = core.motion->Wait(&ready, timeoutMs);
```

反馈速度到达某个数值不能充当控制器已接收覆盖命令的确认。
主线程延时也不能表达控制器触发条件。所有等待应有有限预算。
`TriggerPosCommand` 旧式重载已从活动方法页移出，可在原始 3.6 资料中追溯。
