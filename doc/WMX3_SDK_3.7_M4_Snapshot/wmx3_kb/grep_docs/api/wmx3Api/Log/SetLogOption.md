# wmx3Api::Log::SetLogOption

Kind: method family
Owner: wmx3Api::Log
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::Log::SetLogOption
- SetLogOption
- wmx3Api::Log

## Signatures

```cpp
WMX3APIFUNC SetLogOption(unsigned int channel, LogChannelOptions *pOption);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `LogApi.h` 第 450 行，探针 `p0252`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_log.html#a0ea7af5ded74b896c084727396e73a38

Set the log options for a log channel.

Parameters [in] channel The channel of the log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxLogChannel constant. [in] pOption A pointer
to an object of the LogChannelOptions class that contains the log options.

Remarks

This function sets the log options for a log channel. These options are applied each time a log operation is started by the specified channel.

Before this function is called for a log channel, the default log options are applied (these default log options can be obtained by calling GetLogOption before calling this function).

See also Data Log
