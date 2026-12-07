# wmx3Api::Log::StartLog

Kind: method family
Owner: wmx3Api::Log
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::Log::StartLog
- StartLog
- wmx3Api::Log

## Signatures

```cpp
WMX3APIFUNC StartLog(unsigned int channel);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `LogApi.h` 第 445 行，探针 `p0254`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_log.html#aba650fac0163fd057e78c470d32701ab

Start logging data.

Parameters [in] channel The channel of the log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxLogChannel constant.

Remarks

Before starting to log data, data logging settings must first be set using the SetLog API function.

When this function is called, a file will be immediately created at the file path specified by the SetLog API function. Data will be collected and written to this file until the specified sample time elapses or an error is encountered.

Call the GetLogStatus API function to obtain the status of the logging operation.

See also Data Log
