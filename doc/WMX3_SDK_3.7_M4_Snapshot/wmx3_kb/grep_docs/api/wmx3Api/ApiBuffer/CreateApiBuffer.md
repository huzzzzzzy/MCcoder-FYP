# wmx3Api::ApiBuffer::CreateApiBuffer

Kind: method family
Owner: wmx3Api::ApiBuffer
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::ApiBuffer::CreateApiBuffer
- CreateApiBuffer
- wmx3Api::ApiBuffer

## Signatures

```cpp
WMX3APIFUNC CreateApiBuffer(unsigned int channel, unsigned int size);
```

```cpp
WMX3APIFUNC CreateApiBuffer(unsigned int channel);
```

```cpp
WMX3APIFUNC CreateApiBuffer(unsigned int channel, unsigned int size, SizeUnit::T sizeUnit);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `ApiBufferApi.h` 第 342 行，探针 `p0071`。
- `ApiBufferApi.h` 第 343 行，探针 `p0072`。
- `ApiBufferApi.h` 第 344 行，探针 `p0073`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明 1



Source: classwmx3_api_1_1_api_buffer.html#a77e8e8ae2bec699b85ae13fd8eb3c5a8

Create a memory space for use with the API buffer using the default memory size.

Parameters [in] channel The API buffer channel. This value must be between 0 and maxApiBufferChannel -1.

Remarks

This function creates a memory space for use with the API buffer. See CreateApiBuffer for more information regarding the memory space of an API buffer channel.

Compared to CreateApiBuffer , this function creates a memory space with size equal to maxDefaultApiBufferSize .


## 继承说明 2



Source: classwmx3_api_1_1_api_buffer.html#a77f4f54dcee81c630c2f16963e2b3c64

Create a memory space for use with the API buffer. This function must be called before the API buffer functions can be used.

Parameters [in] channel The API buffer channel. This value must be between 0 and maxApiBufferChannel -1. [in] size The size of the API buffer channel memory space in bytes.

Remarks

This function creates a memory space for use with the API buffer. The API buffer stores data such as the API type and API arguments in this space. An API with large function arguments will require more space in the API buffer to store. The
CommandQueueIsFull error will be returned when attempting to add an API to the buffer when there is not enough space. As API functions in the API buffer are executed, the memory space they occupied will be freed.

A larger memory space will allow more APIs to be stored in the API buffer.

The minimum size of the memory space is 262216 bytes. Specifying a smaller size will cause this function to return the RequestedBufferTooSmall error.

The maximum size of the memory space is 2GB-1Byte (2147483647 bytes). Specifying a larger size will cause this function to return the RequestedBufferTooLarge error.

The created memory space can be closed using FreeApiBuffer . It is not necessary to call the FreeApiBuffer function when closing the engine, as any open API buffer memory spaces are automatically closed when the engine closes.

See also API Buffer


## 继承说明 3



Source: classwmx3_api_1_1_api_buffer.html#a48fef4a4dd7a4006c1b30b27b17e5bbf

Create a memory space for use with the API buffer. The size of the memory space can be specified in one of several units.

Parameters [in] channel The API buffer channel. This value must be between 0 and maxApiBufferChannel -1. [in] size The size of the API buffer channel memory space. The units of the size is specified by the sizeUnit argument. [in] sizeUnit
The units of the size argument. The available options are Byte , Kilobyte , and Megabyte .

Remarks

This function creates a memory space for use with the API buffer. See CreateApiBuffer for more information regarding the memory space of an API buffer channel.

Compared to CreateApiBuffer , the size of the memory space can be specified in one of several units. The units of the memory space has no effect on the API buffer operation. The minimum size of the memory space is 262144 bytes (or the
equivalent in kilobytes or megabytes).


## SDK 3.7 项目用法

- [buffer](../../../guide/sdk37-compat/buffer.md)
