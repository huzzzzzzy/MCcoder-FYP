# wmx3Api::Log::StopLog

Kind: method family
Owner: wmx3Api::Log
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::Log::StopLog
- StopLog
- wmx3Api::Log

## Signatures

```cpp
WMX3APIFUNC StopLog(unsigned int channel);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `LogApi.h` 第 446 行，探针 `p0256`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_log.html#ad2565115a1205c6d96c5c9c9d83d64df

Stop logging data.

Parameters [in] channel The channel of the log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxLogChannel constant.

Remarks

Data logging can be finished before the specified sample time elapses using this function. When this function is called, data logging will stop. Data that had already been written to the log file remain written.
