# wmx3Api::EventControl::EnableEvent

Kind: method family
Owner: wmx3Api::EventControl
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::EventControl::EnableEvent
- EnableEvent
- wmx3Api::EventControl

## Signatures

```cpp
WMX3APIFUNC EnableEvent(int id, bool enable);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `EventApi.h` 第 929 行，探针 `p0022`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_event_control.html#a28651714ee47590e7bdb3574f0796790

Enable or disable an existing event.

Parameters [in] id The event identification number of the event. [in] enable If 0, the event will be disabled. If 1, the event will be enabled.

Remarks

This function enables or disables an existing event. The event is specified by the identification number. The event must first be created using the SetEvent API function.

A disabled event will not be evaluated. A disabled event can later be enabled by another call to this API function.

The initial enabled or disabled state of an event created by a call to SetEvent will depend on the enabled parameter of the Event object passed to SetEvent .


## SDK 3.7 项目用法

- [event](../../../guide/sdk37-compat/event.md)
