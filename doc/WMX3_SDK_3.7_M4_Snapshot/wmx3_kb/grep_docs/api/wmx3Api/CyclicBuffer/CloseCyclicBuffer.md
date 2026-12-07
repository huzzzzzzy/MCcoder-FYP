# wmx3Api::CyclicBuffer::CloseCyclicBuffer

Kind: method family
Owner: wmx3Api::CyclicBuffer
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::CyclicBuffer::CloseCyclicBuffer
- CloseCyclicBuffer
- wmx3Api::CyclicBuffer

## Signatures

```cpp
WMX3APIFUNC CloseCyclicBuffer(int axis);
```

```cpp
WMX3APIFUNC CloseCyclicBuffer(AxisSelection *pAxisSelection);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `CyclicBufferApi.h` 第 123 行，探针 `p0209`。
- `CyclicBufferApi.h` 第 124 行，探针 `p0210`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明 1



Source: classwmx3_api_1_1_cyclic_buffer.html#a648ae85ad1084d1e7592b00a1d3db0e2

Close the cyclic buffer memory space of multiple axes.

Parameters [in] pAxisSelection A pointer to a AxisSelection that specifies which axes to close the cyclic buffer memory space of.

Remarks

This function is an overload of CloseCyclicBuffer that closes the cyclic buffer memory space for multiple axes.


## 继承说明 2



Source: classwmx3_api_1_1_cyclic_buffer.html#acd501b61ce1b086be7dd50785b9ad35e

Close the cyclic buffer memory space of an axis.

Parameters [in] axis The axis to close the cyclic buffer memory space of.

Remarks

Cyclic buffer memory space that is opened with the OpenCyclicBuffer function can be closed with this function. Any cyclic buffer memory spaces that remain opened when the engine closes will be automatically closed.
