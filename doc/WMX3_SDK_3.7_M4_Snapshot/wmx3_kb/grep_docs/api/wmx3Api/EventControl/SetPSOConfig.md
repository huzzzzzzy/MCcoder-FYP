# wmx3Api::EventControl::SetPSOConfig

Kind: method family
Owner: wmx3Api::EventControl
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::EventControl::SetPSOConfig
- SetPSOConfig
- wmx3Api::EventControl

## Signatures

```cpp
WMX3APIFUNC SetPSOConfig(unsigned int channel, ComparisonType::T type, ComparatorSource *pSource, PSOOutput *pOutput, double minDurationMilliseconds, PSOOption *pOption = NULL);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `EventApi.h` 第 970 行，探针 `p0186`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_event_control.html#a1d286abaf9f186034c13ffcdda07285e

Set parameters for a position synchronous output channel. A position synchronous output channel is able to output an output signal when certain conditions, such as an axis reaching a certain position, are met.

Parameters [in] channel The channel of the position synchronous output. The number of available channels is contained in the maxPsoChannel constant. [in] type The type of comparison to perform. [in] pSource The source to use for the
comparison. [in] pOutput A pointer to an PSOOutput class object that specifies the type and address of the output to set based on the result of the comparison. [in] minDurationMilliseconds The duration to keep the output set after the
comparison changes from true to false. The output will be set while the comparison yields true, and for the period specified in this argument after the comparison changes from true to false. This value has units of milliseconds. [in]
pOption An optional argument that is a pointer to a class containing additional position synchronous output options.

See also Position Synchronous Output (PSO)


## SDK 3.7 项目用法

- [pso](../../../guide/sdk37-compat/pso.md)
