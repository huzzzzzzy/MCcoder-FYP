# wmx3Api::AdvMotion::AddPathIntplWithRotationCommand

Kind: method family
Owner: wmx3Api::AdvMotion
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::AdvMotion::AddPathIntplWithRotationCommand
- AddPathIntplWithRotationCommand
- wmx3Api::AdvMotion

## Signatures

```cpp
WMX3APIFUNC AddPathIntplWithRotationCommand(int channel, PathIntplWithRotationCommand *pCommand);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `AdvancedMotionApi.h` 第 911 行，探针 `p0114`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_adv_motion.html#abbc8e17db71c2a9030c729e7e68d0d50

Add interpolation commands to a path interpolation with rotation channel.

Parameters [in] channel The channel of the path interpolation with rotation. The maximum number of available channels is maxPathIntplWithRotationChannel . [in] pCommand A pointer to a PathIntplWithRotationCommand object that contains the
path interpolation with rotation command data.

Remarks

This function adds interpolation commands to a path interpolation with rotation channel. The added commands are not executed until the StartPathIntplWithRotation function is called.

Before adding point segment commands, buffer memory for path interpolation with rotation must be allocated using the CreatePathIntplWithRotationBuffer function.

Before adding point segment commands, the path interpolation channel must be configured using the SetPathIntplWithRotationConfiguration function.

Calling this function for the first time after clearing a path interpolation with rotation channel fixes the starting position of the X axis, Y axis, rotational axis, and if enabled, the Z axis on the path. Moving the X axis, Y axis,
rotational axis, or Z axis after calling this function will move the axis off the path and cause the StartPathIntplWithRotation function to return the PathInterpolationAxesHaveBeenMoved error. If this occurs, the path interpolation with
rotation channel must be cleared and the path must be defined again.

See also Path Interpolation with Rotation
