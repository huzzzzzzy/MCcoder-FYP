# wmx3Api::EventControl::RemoveEvent

Kind: method family
Owner: wmx3Api::EventControl
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::EventControl::RemoveEvent
- RemoveEvent
- wmx3Api::EventControl

## Signatures

```cpp
WMX3APIFUNC RemoveEvent(int id);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `EventApi.h` 第 930 行，探针 `p0024`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_event_control.html#aa330b3226b7ab5a51c6c2a47df59a43b

Remove an existing event.

Parameters [in] id The event identification number of the event.

Remarks

This function removes an existing event. The event is specified by the identification number.

This function will permanently remove an event. The event identification number of the event will be freed, and may be assigned to events defined later.

This function blocks execution and will return at the end of the next cyclic interrupt. If communication is stopped (and events are not being processed), this function is non-blocking and will remove the event immediately.


## SDK 3.7 项目用法

- [event](../../../guide/sdk37-compat/event.md)
