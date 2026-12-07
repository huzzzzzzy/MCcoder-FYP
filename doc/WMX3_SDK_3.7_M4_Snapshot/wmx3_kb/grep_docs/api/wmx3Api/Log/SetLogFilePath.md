# wmx3Api::Log::SetLogFilePath

Kind: method family
Owner: wmx3Api::Log
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::Log::SetLogFilePath
- SetLogFilePath
- wmx3Api::Log

## Signatures

```cpp
WMX3APIFUNC SetLogFilePath(unsigned int channel, LogFilePathA *pPath);
```

```cpp
WMX3APIFUNC SetLogFilePath(unsigned int channel, LogFilePathW *pPath);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `LogApi.h` 第 452 行，探针 `p0249`。
- `LogApi.h` 第 454 行，探针 `p0250`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明 1



Source: classwmx3_api_1_1_log.html#a844599f5178184590b8de12e157375b5

Set the file path for a log channel.

Parameters [in] channel The channel of the log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxLogChannel constant. [in] pPath A pointer
to an object of the LogFilePathA class that contains the file path.

Remarks

This function sets the file path for a log channel. Log operations started by the specified channel will save the log file to this file path.

The directory specified in dirPath must exist. Otherwise, the log operation will generate a WriteFail error.

The file path is specified as a char string. To specify the file path as a wchar_t string, use the SetLogFilePath function.

If a log operation is started for a log channel before calling this function, the log file is saved to the default file path of "C:\wmx3_logfile.txt".


## 继承说明 2



Source: classwmx3_api_1_1_log.html#ae02b12ad8af9c6614a7d95f7baefc0d8

Set the file path for a log channel.

Parameters [in] channel The channel of the log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxLogChannel constant. [in] pPath A pointer
to an object of the LogFilePathW class that contains the file path.

Remarks

This function sets the file path for a log channel. Log operations started by the specified channel will save the log file to this file path.

The directory specified in dirPath must exist. Otherwise, the log operation will generate a WriteFail error.

The file path is specified as a wchar_t string. To specify the file path as a char string, use the SetLogFilePath function.

If a log operation is started for a log channel before calling this function, the log file is saved to the default file path of "C:\wmx3_logfile.txt".
