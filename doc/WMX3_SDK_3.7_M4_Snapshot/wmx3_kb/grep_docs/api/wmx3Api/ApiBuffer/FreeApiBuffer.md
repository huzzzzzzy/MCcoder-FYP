# wmx3Api::ApiBuffer::FreeApiBuffer

Kind: method family
Owner: wmx3Api::ApiBuffer
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::ApiBuffer::FreeApiBuffer
- FreeApiBuffer
- wmx3Api::ApiBuffer

## Signatures

```cpp
WMX3APIFUNC FreeApiBuffer(unsigned int channel);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `ApiBufferApi.h` 第 345 行，探针 `p0080`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_api_buffer.html#a35d379db4b22ac767730eed3bfb25314

Close an API buffer memory space.

Remarks

This function closes an API buffer memory space created by CreateApiBuffer . API buffer memory spaces that remain open when the engine is closed will automatically be closed. An error will be returned if this function is called while the
API buffer is executing.


## SDK 3.7 项目用法

- [buffer](../../../guide/sdk37-compat/buffer.md)
