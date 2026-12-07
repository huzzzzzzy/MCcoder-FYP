# wmx3Api::EventControl::GetPSOStatus

Kind: method family
Owner: wmx3Api::EventControl
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::EventControl::GetPSOStatus
- GetPSOStatus
- wmx3Api::EventControl

## Signatures

```cpp
WMX3APIFUNC GetPSOStatus(unsigned int channel, PSOStatus *pStatus);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `EventApi.h` 第 982 行，探针 `p0184`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_event_control.html#ad4c4988fbf2606f16f82912d6f513ffc

Get the state of a position synchronous output channel.

Parameters [in] channel The channel of the position synchronous output. The number of available channels is contained in the maxPsoChannel constant. [out] pStatus A pointer to a PSOStatus class object that contains the state of the position
synchronous output channel.


## SDK 3.7 项目用法

- [pso](../../../guide/sdk37-compat/pso.md)
