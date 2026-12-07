# wmx3Api::Log::SetLog

Kind: method family
Owner: wmx3Api::Log
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::Log::SetLog
- SetLog
- wmx3Api::Log

## Signatures

```cpp
WMX3APIFUNC SetLog(unsigned int channel, LogInput* input);
```

```cpp
WMX3APIFUNC SetLog(unsigned int channel, const char *pPath, unsigned int milliseconds, unsigned int samplePeriodInCycles, AxisSelection *pAxisSelection, LogOptions *pOptions, unsigned int mode, unsigned int burstWriteLines = 4, unsigned int scale = 9);
```

```cpp
WMX3APIFUNC SetLog(unsigned int channel, const wchar_t *pPath, unsigned int milliseconds, unsigned int samplePeriodInCycles, AxisSelection *pAxisSelection, LogOptions *pOptions, unsigned int mode, unsigned int burstWriteLines = 4, unsigned int scale = 9);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `LogApi.h` 第 449 行，探针 `p0244`。
- `LogApi.h` 第 464 行，探针 `p0245`。
- `LogApi.h` 第 469 行，探针 `p0246`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明 1



Source: classwmx3_api_1_1_log.html#a7212e47915798c746d72fe53ff6828b7

Specify data to be collected by the logging operation.

Parameters [in] channel The channel of the log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxLogChannel constant. [in] input A pointer
to an object of a class that inherits the LogInput class.

Remarks

This function specifies which data to be collected by the logging operation.

Each module that contains data that can be logged defines a class that inherits the LogInput class. For example, the CoreMotion module defines the CoreMotionLogInput class, which can be used to collect axis data such as position commands.
The IO module defines the IOLogInput , which can be used to collect I/O data.

Data from multiple modules may be logged simultaneously. To do so, call this function multiple times, passing in a different LogInput object each time. For example, to collect the position command data of an axis and I/O data in a single
log file, call this function passing an CoreMotionLogInput object, and then call this function again passing an IOLogInput object.

If the data to collect from a module has been specified already, calling this function again for the same module will overwrite the set of data to collect.

This function allocates memory each time it is called. If there is not enough contiguous memory in the real time operating system space, an error will be returned.

The memory allocated by this function is released when the log operation finishes. To start another log operation, this function must be called again.

See also Data Log


## 继承说明 2



Source: classwmx3_api_1_1_log.html#a1748821482d04a4ec19cb898f246c71b

Set data logging settings. This function is deprecated and is replaced by the SetLog function. This function will be removed in a future version.

Parameters [in] channel The channel of the log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxLogChannel constant. [in] pPath The
absolute file path to save the log file to. [in] milliseconds The number of milliseconds to collect data samples to write to the log. [in] samplePeriodInCycles The sampling period in units of communication cycles. This value determines the
frequency at which data samples are taken. When set to 1, samples will be collected every cycle. [in] pAxisSelection A pointer to an AxisSelection class object that specifies the axes to collect the data of. [in] pOptions A pointer to a
LogOptions class object that specifies what data to collect. [in] mode Reserved. This value is ignored. [in] burstWriteLines The number of lines to write at once. This value must be between 4 and 1020. A value that is too small can increase
the load on the engine due to frequent file writing, and a value that is too large can put a large instantaneous load on the engine (although these loads should not affect the cyclic operation of the engine). In most cases, the default
value of 4 is suitable. [in] scale The number of decimal places to write for floating point data.

Remarks

This function sets the data log settings, but will not start logging data. Use the StartLog API function to start collecting log data using the specified settings.

The log function can collect the command and feedback data for every communication cycle during the logging period. This information can be used to obtain an accurate picture of the operation of the machine.

The logged data is saved to a text file. If a file with the same name already exists in the specified file path, it will be overwritten by this function.

Each row of the data log contains data for a particular communication cycle. Data values are separated by tab characters. The first row of the data log contains a text representation of the data stored in that column. The first column of
the data log always stores the communication cycle number.

A sample data log is as follows:

CYCLE | CMDPOS 0 | FBPOS 0 | CMDPOS 1 | FBPOS 1
10000 | 150000.000000 | 150000.000000 | 320000.000000 | 320000.000000
10001 | 150000.000000 | 150000.000000 | 320000.000000 | 320000.000000
10002 | 150000.000000 | 150000.000000 | 320000.000000 | 320000.000000
10003 | 150000.000000 | 150000.000000 | 320000.000000 | 320000.000000
10004 | 150000.000000 | 150000.000000 | 320000.000000 | 320000.000000

In this example, the first column contains the cycle time, the second column contains the position command for axis 0, the third column contains the position feedback for axis 0, the fourth column contains the position command for axis 1,
and the fifth column contains the position feedback for axis 1.


## 继承说明 3



Source: classwmx3_api_1_1_log.html#afa03fa098922e00b1e795b502f18f341

Set data logging settings. This function is deprecated and is replaced by the SetLog function. This function will be removed in a future version.

Parameters [in] channel The channel of the log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxLogChannel constant. [in] pPath The
absolute file path to save the log file to. [in] milliseconds The number of milliseconds to collect data samples to write to the log. [in] samplePeriodInCycles The sampling period in units of communication cycles. This value determines the
frequency at which data samples are taken. When set to 1, samples will be collected every cycle. [in] pAxisSelection A pointer to an AxisSelection class object that specifies the axes to collect the data of. [in] pOptions A pointer to a
LogOptions class object that specifies what data to collect. [in] mode Reserved. This value is ignored. [in] burstWriteLines The number of lines to write at once. This value should be between 4 and 1020 to prevent write buffer overflow
errors. Increasing this value may reduce the load on the CPU. [in] scale The number of decimal places to write for floating point data.

Remarks

This function is a variation of SetLog that accepts a wchar_t array for the file path string. Use this function when using Unicode character sets.


## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
