# wmx3Api::ApiBuffer::StartRecordBufferChannel

Kind: method family
Owner: wmx3Api::ApiBuffer
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::ApiBuffer::StartRecordBufferChannel
- StartRecordBufferChannel
- wmx3Api::ApiBuffer

## Signatures

```cpp
WMX3APIFUNC StartRecordBufferChannel(unsigned int channel);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `ApiBufferApi.h` 第 347 行，探针 `p0085`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_api_buffer.html#adc2f29e2eb1dbdf2184b21b74a668c1e

Start recording APIs to the API buffer channel.

Parameters [in] channel The API buffer channel. This value must be between 0 and maxApiBufferChannel -1.

Remarks

After calling this function, subsequent calls to WMX3 APIs (from any WMX3 library) from the device calling this function will cause the API to be stored in the API buffer instead of being executed immediately. The recorded API sequence can
be executed using the Execute function.

WMX3 APIs related to API buffer control will not be stored in the API buffer. These APIs include:

CreateApiBuffer FreeApiBuffer StartRecordBufferChannel EndRecordBufferChannel GetRecordingBufferChannel Execute Halt Clear Rewind ApiBuffer::GetStatus

Certain WMX3 APIs related to engine control or using a different data flow channel will not be stored in the API buffer while recording. These APIs include:

StartEngine RestartEngine StopEngine CreateDevice CloseDevice GetDeviceID AutoQuitWithoutActiveDev SetWatchdog GetWatchdog ResetWatchdogTimer SetStatistic GetStatistic GetAllDevices SetDeviceName GetDeviceName IO::SetOutBitEx
IO::SetOutByteEx IO::SetOutBytesEx IO::SetOutBitsEx IO::GetInBitEx IO::GetInByteEx IO::GetInBytesEx IO::GetOutBitEx IO::GetOutByteEx IO::GetOutBytesEx Log::GetMemoryLogData CyclicBuffer::AddCommand CyclicBuffer::Execute CyclicBuffer::Abort
CyclicBuffer::GetStatus Config::Export Config::Import Config::GetAndExportAll Config::ImportAndSetAll ErrorToString (of each module)

Some WMX3 APIs in the ApiBuffer class can only be added to the API buffer and cannot be executed directly. These APIs include:

ApiBuffer::Sleep ApiBuffer::Wait ApiBuffer::FlowIf ApiBuffer::FlowElseIf ApiBuffer::FlowElse ApiBuffer::FlowEndIf

Function arguments that return a value are ignored during API buffer execution. The API buffer is not suitable for functions with a main purpose of returning a value.

The buffer channel must have been allocated a memory space using the CreateApiBuffer beforehand.

The device information is stored in the WMX3Api class and not the ApiBuffer class. If multiple ApiBuffer objects are created passing in the same WMX3Api object, they will share the same device (and the same API buffer recording state).

If other threads are using the same device, API functions called by the other threads will also be appended to the API buffer instead of being executed. To prevent this, create a separate device that will be used to append API functions to
the API buffer. A new device can be created using the CreateDevice function.

To stop recording APIs to the API buffer channel for this device, call the EndRecordBufferChannel function.

If this function is called while already recording API functions to the specified API buffer channel, this function will return the AlreadyRecordingForSpecifiedChannel error. If this function is called while recording API functions to a
different API buffer channel, this function will change the recording channel to the specified channel.

See also API Buffer


## SDK 3.7 项目用法

- [buffer](../../../guide/sdk37-compat/buffer.md)
- [io](../../../guide/sdk37-compat/io.md)
