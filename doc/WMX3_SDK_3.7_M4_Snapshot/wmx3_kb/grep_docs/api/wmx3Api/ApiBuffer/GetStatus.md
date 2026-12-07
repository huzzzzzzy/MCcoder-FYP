# wmx3Api::ApiBuffer::GetStatus

Kind: method family
Owner: wmx3Api::ApiBuffer
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::ApiBuffer::GetStatus
- GetStatus
- wmx3Api::ApiBuffer

## Signatures

```cpp
WMX3APIFUNC GetStatus(unsigned int channel, ApiBufferStatus* pStatus);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `ApiBufferApi.h` 第 360 行，探针 `p0135`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_api_buffer.html#a6011e78f0062224d11f91f8135c126c4

Get the current status of an API buffer.

Parameters [in] channel The API buffer channel to get the status. [out] pStatus A pointer to a ApiBufferStatus that will contain the current status of the API buffer.

Remarks

This function will obtain the current status of an API buffer channel. This function should be called cyclically to continuously check the operation of the API buffer channel.


## SDK 3.7 项目用法

- [buffer](../../../guide/sdk37-compat/buffer.md)
