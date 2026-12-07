# wmx3Api::AdvMotion::CreatePathIntplLookaheadBuffer

Kind: method family
Owner: wmx3Api::AdvMotion
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::AdvMotion::CreatePathIntplLookaheadBuffer
- CreatePathIntplLookaheadBuffer
- wmx3Api::AdvMotion

## Signatures

```cpp
WMX3APIFUNC CreatePathIntplLookaheadBuffer(int channel, unsigned int points);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `AdvancedMotionApi.h` 第 917 行，探针 `p0156`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_adv_motion.html#aa0ac67c0408852ccd25080be2940ae1f

Allocate buffer memory for a path interpolation with look ahead channel.

Parameters [in] channel The channel of the path interpolation with look ahead. The maximum number of available channels is maxPathIntplLookaheadChannel . [in] points The number of points to allocate memory for. Each linear or circular
interpolation segment in the path occupies at least two points, and more if the segment distance is greater than the sample distance. For example, a linear interpolation with a length of 500 user units and a sample distance of 10 user units
will occupy 500 / 10 = 50 points.

Remarks

When the WMX3 engine is started, no memory is allocated for execution of path interpolation with look ahead. This function must be called before a path interpolation with look ahead channel can execute motion commands.

Each channel has a separate buffer memory space. This function must be called for each path interpolation channel before that channel can execute motion commands.

Allocating buffer memory space is an operation that can fail due to lack of memory space or fragmentation of memory. For deterministic operation, this function should be called during initialization to allocate memory for all path
interpolation channels that will potentially be used by the program.

The maximum size of the buffer memory space of a path interpolation with look ahead channel is 2GB-1Byte (2147483647 bytes). Specifying a larger size will cause this function to return the RequestedBufferTooLarge error.

It is not necessary to call this function again after buffer memory has been allocated once. The ClearPathIntplLookahead function will clear the contents of the buffer memory, but will not free the buffer memory itself. (When the WMX3
engine is restarted, this function must be called again to allocate buffer memory.)

Buffer memory that has been allocated can be freed using the FreePathIntplLookaheadBuffer function. After freeing the buffer memory of a path interpolation with look ahead channel, this function can be called again to reallocate a different
amount of buffer memory.

It is not necessary to free allocated memory using FreePathIntplLookaheadBuffer before exiting the program. Any allocated memory is automatically freed when the WMX3 engine is closed.

The GetPathIntplLookaheadBytesPerPoint function can be used to convert the buffer memory size from points to bytes.

See also Path Interpolation with Look Ahead
