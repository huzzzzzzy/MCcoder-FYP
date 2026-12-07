# wmx3Api::CyclicBuffer::OpenCyclicBuffer

Kind: method family
Owner: wmx3Api::CyclicBuffer
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::CyclicBuffer::OpenCyclicBuffer
- OpenCyclicBuffer
- wmx3Api::CyclicBuffer

## Signatures

```cpp
WMX3APIFUNC OpenCyclicBuffer(int axis, unsigned int numOfCycles);
```

```cpp
WMX3APIFUNC OpenCyclicBuffer(AxisSelection *pAxisSelection, unsigned int numOfCycles);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `CyclicBufferApi.h` 第 121 行，探针 `p0213`。
- `CyclicBufferApi.h` 第 122 行，探针 `p0214`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明 1



Source: classwmx3_api_1_1_cyclic_buffer.html#a719540a5b252c8e6269d73c57934830a

Create a new cyclic buffer memory space for multiple axes.

Parameters [in] pAxisSelection A pointer to a AxisSelection that specifies which axes to create the cyclic buffer memory space for. [in] numOfCycles The number of cycles of data that can fit in the cyclic buffer memory space. Each cycle of
data is represented by the CyclicBufferSingleAxisCommand class. This memory space is allocated to each axis specified by the pAxisSelection argument.

Remarks

This function is an overload of OpenCyclicBuffer that opens the cyclic buffer memory space for multiple axes.


## 继承说明 2



Source: classwmx3_api_1_1_cyclic_buffer.html#a129b87354acc7e049c34a678391ea56b

Create a new cyclic buffer memory space for an axis.

Parameters [in] axis The axis to create the cyclic buffer memory space for. [in] numOfCycles The number of cycles of data that can fit in the cyclic buffer memory space. Each cycle of data is represented by the CyclicBufferSingleAxisCommand
class.

Remarks

The cyclic buffer memory space stores the queued cyclic commands.

One command is consumed each communication cycle while the cyclic buffer is running.

A larger cyclic buffer memory space can store more cyclic buffer commands in advance. Each cyclic command takes the size of CyclicBufferSingleAxisCommand to store.

The maximum size of the cyclic buffer memory space is 2GB-1Byte (2147483647 bytes). Specifying a larger size will cause this function to return the RequestedBufferTooLarge error.

Opened cyclic buffer memory spaces can be closed using CloseCyclicBuffer . Any cyclic buffer memory spaces that remain opened when the engine closes will be automatically closed.
