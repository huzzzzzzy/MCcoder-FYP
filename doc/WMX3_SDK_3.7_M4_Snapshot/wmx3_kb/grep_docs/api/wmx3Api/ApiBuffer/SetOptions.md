# wmx3Api::ApiBuffer::SetOptions

Kind: method family
Owner: wmx3Api::ApiBuffer
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::ApiBuffer::SetOptions
- SetOptions
- wmx3Api::ApiBuffer

## Signatures

```cpp
WMX3APIFUNC SetOptions(unsigned int channel, ApiBufferOptions *pOptions);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `ApiBufferApi.h` 第 362 行，探针 `p0180`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_api_buffer.html#a85139751030b51086c130f9ac71384c3

Set options for an API buffer.

Parameters [in] channel The API buffer channel to set the options. [in] pOptions A pointer to an object of the ApiBufferOptions class that contains execution options for the API buffer.

Remarks

This function will set the execution options of an API buffer channel. The execution options affect how the API buffer will be executed. See ApiBufferOptions for additional information regarding each available option.

If this function is not called, the default execution options will be used.


## SDK 3.7 项目用法

- [buffer](../../../guide/sdk37-compat/buffer.md)
