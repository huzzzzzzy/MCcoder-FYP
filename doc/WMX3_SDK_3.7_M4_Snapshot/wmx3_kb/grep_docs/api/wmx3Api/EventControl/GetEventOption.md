# wmx3Api::EventControl::GetEventOption

Kind: method family
Owner: wmx3Api::EventControl
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::EventControl::GetEventOption
- GetEventOption
- wmx3Api::EventControl

## Signatures

```cpp
WMX3APIFUNC GetEventOption(int id, EventOption* pOption);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `EventApi.h` 第 920 行，探针 `p0096`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_event_control.html#a6ac74da6e5f726e18b8a23f435f501e7

Get the option settings of an existing event.

Parameters [in] id The event identification number of the event. [out] pOption A pointer to an object of the EventOption class that will contain the option settings of the event.

Remarks

This function reads the option settings of an event. The event is specified by the identification number.


## SDK 3.7 项目用法

- [event](../../../guide/sdk37-compat/event.md)
