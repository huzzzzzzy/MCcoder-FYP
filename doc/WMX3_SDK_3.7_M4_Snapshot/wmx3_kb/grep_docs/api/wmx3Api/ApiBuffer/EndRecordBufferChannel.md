# wmx3Api::ApiBuffer::EndRecordBufferChannel

Kind: method family
Owner: wmx3Api::ApiBuffer
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::ApiBuffer::EndRecordBufferChannel
- EndRecordBufferChannel
- wmx3Api::ApiBuffer

## Signatures

```cpp
WMX3APIFUNC EndRecordBufferChannel();
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `ApiBufferApi.h` 第 348 行，探针 `p0075`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_api_buffer.html#abc0f813a7739e47d82577e33c85cace3

End recording APIs to the API buffer channel.

Remarks

After calling this function, subsequent calls to WMX3 APIs (from any WMX3 library) from the device calling this function will be executed normally.

To resume recording APIs to the API buffer channel for this device, call the StartRecordBufferChannel function.

If this function is called while not recording API functions to an API buffer channel, this function will return the NotRecording error.


## SDK 3.7 项目用法

- [buffer](../../../guide/sdk37-compat/buffer.md)
