# wmx3Api::ApiBuffer::Execute

Kind: method family
Owner: wmx3Api::ApiBuffer
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::ApiBuffer::Execute
- Execute
- wmx3Api::ApiBuffer

## Signatures

```cpp
WMX3APIFUNC Execute(unsigned int channel);
```

```cpp
WMX3APIFUNC Execute(ApiBufferChannelSelection *pChannelSelection);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `ApiBufferApi.h` 第 351 行，探针 `p0077`。
- `ApiBufferApi.h` 第 352 行，探针 `p0078`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_api_buffer.html#a2dbf7eee9c7659926a3d5ea13ca5fd9b

Execute an API buffer.

Parameters [in] channel The API buffer channel to execute.

Remarks

This function starts the execution an API buffer channel. APIs in the API buffer channel will be executed in the order that they were added to the buffer. Functions such as Wait can delay the execution of APIs, which may be useful if the
API buffer contains several motions that must be executed one after the other after each motion completes.

It is possible to dynamically add more APIs to the API buffer as it executes. As long as there is a steady flow of new APIs, the API buffer can continue executing indefinitely. As the memory used to store APIs in the API buffer is limited,
dynamically adding API functions to the API buffer can cause older APIs that have already executed to be overwritten. If this occurs, the API buffer cannot be rewound with Rewind .

This function will block until the API buffer channel starts (typically for 1ms). At the time that this function returns without any errors, any other function in this class can be called assuming that the API buffer channel has started
executing APIs.

See also API Buffer


## SDK 3.7 项目用法

- [buffer](../../../guide/sdk37-compat/buffer.md)
