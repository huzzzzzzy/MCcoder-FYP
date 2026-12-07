# wmx3Api::AdvMotion::CreateSplineBuffer

Kind: method family
Owner: wmx3Api::AdvMotion
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::AdvMotion::CreateSplineBuffer
- CreateSplineBuffer
- wmx3Api::AdvMotion

## Signatures

```cpp
WMX3APIFUNC CreateSplineBuffer(int channel, unsigned int points);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `AdvancedMotionApi.h` 第 871 行，探针 `p0049`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_adv_motion.html#a711408d7deb967a4375f71f5db142e5d

Allocate buffer memory for a spline execution channel.

Parameters [in] channel The spline execution channel. The maximum number of available channels is maxSplineChannel . [in] points The number of points to allocate memory for. Each spline point occupies one point in the memory. Setting the
sampleMultiplier parameter of a VelAccLimitedSplineCommand to a value greater than 1 will multiply the number of points occupied by one spline point. For example, if sampleMultiplier is set to 10, each point in the spline will require 10
points worth of buffer memory to store.

Remarks

When the WMX3 engine is started, no memory is allocated for execution of spline motion commands. This function must be called before a spline motion command can be executed.

Each channel has a separate buffer memory space. This function must be called for each channel before that channel can execute spline motion commands. Each channel can execute one spline motion command at one time. To execute two spline
motion commands at the same time, buffer memory space must be allocated for two channels. However, if two spline motion commands are executed sequentially with no overlap, only one channel is required, even if the spline motion commands
control different axes.

Allocating buffer memory space is an operation that can fail due to lack of memory space or fragmentation of memory. For deterministic operation, this function should be called during initialization to allocate memory for all spline
execution channels that will potentially be used by the program.

The maximum size of the buffer memory space of a spline execution channel is 2GB-1Byte (2147483647 bytes). Specifying a larger size will cause this function to return the RequestedBufferTooLarge error.

It is not necessary to call this function again after buffer memory has been allocated once. (When the WMX3 engine is restarted, this function must be called again to allocate buffer memory.)

Buffer memory that has been allocated can be freed using the FreeSplineBuffer function. After freeing the buffer memory of a spline execution channel, this function can be called again to reallocate a different amount of buffer memory.

It is not necessary to free allocated memory using FreeSplineBuffer before exiting the program. Any allocated memory is automatically freed when the WMX3 engine is closed.

The GetSplineBufferPoints function can be used to find the amount of buffer memory currently allocated to a spline execution channel.

The GetSplineBytesPerPoint function can be used to convert the buffer memory size from points to bytes.

See also Spline
