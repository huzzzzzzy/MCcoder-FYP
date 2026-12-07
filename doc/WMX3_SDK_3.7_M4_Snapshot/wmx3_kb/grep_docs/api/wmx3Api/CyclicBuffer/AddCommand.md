# wmx3Api::CyclicBuffer::AddCommand

Kind: method family
Owner: wmx3Api::CyclicBuffer
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::CyclicBuffer::AddCommand
- AddCommand
- wmx3Api::CyclicBuffer

## Signatures

```cpp
WMX3APIFUNC AddCommand(int axis, CyclicBufferSingleAxisCommand *pCmd);
```

```cpp
WMX3APIFUNC AddCommand(int axis, CyclicBufferSingleAxisCommand *pCmd, int count);
```

```cpp
WMX3APIFUNC AddCommand(AxisSelection *pAxisSelection, CyclicBufferMultiAxisCommands *pCmds);
```

```cpp
WMX3APIFUNC AddCommand(AxisSelection *pAxisSelection, CyclicBufferMultiAxisCommands *pCmds, int count);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `CyclicBufferApi.h` 第 126 行，探针 `p0203`。
- `CyclicBufferApi.h` 第 127 行，探针 `p0204`。
- `CyclicBufferApi.h` 第 129 行，探针 `p0205`。
- `CyclicBufferApi.h` 第 130 行，探针 `p0206`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明 1



Source: classwmx3_api_1_1_cyclic_buffer.html#ac2d3142b0e4065fcf5db9e282e474b15

Add one position command data each to the cyclic position command buffer of multiple axes.

Parameters [in] pAxisSelection A pointer to a AxisSelection that specifies which axes to append the cyclic position command data to. [in] pCmds A pointer to a CyclicBufferMultiAxisCommands class that contains the cyclic position command
data of multiple axes.

Remarks

This function is a variation of the AddCommand function that appends one position command data each to multiple axes.


## 继承说明 2



Source: classwmx3_api_1_1_cyclic_buffer.html#af0b480b2307349c929b30f9204a755b1

Add any number of position command data to the cyclic position command buffer of multiple axes.

Parameters [in] pAxisSelection A pointer to a AxisSelection that specifies which axes to append the cyclic position command data to. [in] pCmds An array of objects of the CyclicBufferMultiAxisCommands class that contains the cyclic position
command data. The number of objects in the array must equal the "count" argument. [in] count The number of objects in the pCmds array.

Remarks

This function is a variation of the AddCommand function that appends any number of position command data to multiple axes.


## 继承说明 3



Source: classwmx3_api_1_1_cyclic_buffer.html#a633a8681264664103801279e42e2f870

Add one position command data to the cyclic position command buffer of one axis.

Parameters [in] axis The axis to append the cyclic position command data to. [in] pCmd A pointer to a CyclicBufferSingleAxisCommand class that contains the cyclic position command data.

Remarks

If the cyclic position command buffer does not have enough space remaining to append a point, a BufferSizeIsNotEnough error is returned and no data is appended to the buffer.


## 继承说明 4



Source: classwmx3_api_1_1_cyclic_buffer.html#adb5f303bf45934a099712e6471ebf4e1

Add any number of position command data to the cyclic position command buffer of one axis.

Parameters [in] axis The axis to append the cyclic position command data to. [in] pCmd An array of objects of the CyclicBufferSingleAxisCommand class that contains the cyclic position command data. The number of objects in the array must
equal the "count" argument. [in] count The number of objects in the pCmd array.

Remarks

If the cyclic position command buffer does not have enough space remaining to append the specified number of points, a BufferSizeIsNotEnough error is returned and no data is appended to the buffer.
