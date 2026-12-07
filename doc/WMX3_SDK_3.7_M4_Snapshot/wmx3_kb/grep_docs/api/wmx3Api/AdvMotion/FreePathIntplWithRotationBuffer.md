# wmx3Api::AdvMotion::FreePathIntplWithRotationBuffer

Kind: method family
Owner: wmx3Api::AdvMotion
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::AdvMotion::FreePathIntplWithRotationBuffer
- FreePathIntplWithRotationBuffer
- wmx3Api::AdvMotion

## Signatures

```cpp
WMX3APIFUNC FreePathIntplWithRotationBuffer(int channel);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `AdvancedMotionApi.h` 第 908 行，探针 `p0118`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_adv_motion.html#afe2b91d44e6c17a9022d7fb7ad97ba88

Free buffer memory for a path interpolation with rotation channel.

Parameters [in] channel The channel of the path interpolation with rotation. The maximum number of available channels is maxPathIntplWithRotationChannel .

Remarks

This function frees the buffer memory that has been allocated with the CreatePathIntplWithRotationBuffer function. This allows CreatePathIntplWithRotationBuffer to be called again to allocate a different amount of memory.

It is not necessary to call this function before exiting the program, as any allocated memory is automatically freed when the WMX3 engine closes.

The freed memory, after a brief delay, will become available for the system to use for another purpose.
