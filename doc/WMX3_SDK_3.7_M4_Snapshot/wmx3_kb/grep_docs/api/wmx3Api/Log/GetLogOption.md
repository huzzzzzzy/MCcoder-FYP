# wmx3Api::Log::GetLogOption

Kind: method family
Owner: wmx3Api::Log
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::Log::GetLogOption
- GetLogOption
- wmx3Api::Log

## Signatures

```cpp
WMX3APIFUNC GetLogOption(unsigned int channel, LogChannelOptions *pOption);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `LogApi.h` 第 451 行，探针 `p0240`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_log.html#a1afd19ceac8162873c43b87da0711344

Get the log options for a log channel.

Parameters [in] channel The channel of the log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxLogChannel constant. [out] pOption A
pointer to an object of the LogChannelOptions class will contain the log options.

Remarks

This function gets the log options for a log channel.
