# wmx3Api::AdvMotion::AddPathIntplLookaheadCommand

Kind: method family
Owner: wmx3Api::AdvMotion
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::AdvMotion::AddPathIntplLookaheadCommand
- AddPathIntplLookaheadCommand
- wmx3Api::AdvMotion

## Signatures

```cpp
WMX3APIFUNC AddPathIntplLookaheadCommand(int channel, PathIntplLookaheadCommand *pCommand);
```

```cpp
WMX3APIFUNC AddPathIntplLookaheadCommand(int channel, unsigned int numCommands, PathIntplLookaheadCommand *pCommand);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `AdvancedMotionApi.h` 第 921 行，探针 `p0153`。
- `AdvancedMotionApi.h` 第 922 行，探针 `p0154`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明 1



Source: classwmx3_api_1_1_adv_motion.html#a973d629fcb169b9739c3eee232c28593

Add interpolation commands to a path interpolation with look ahead channel.

Parameters [in] channel The channel of the path interpolation with look ahead. The maximum number of available channels is maxPathIntplLookaheadChannel . [in] pCommand A pointer to a PathIntplLookaheadCommand object that contains the path
interpolation with look ahead command data.

Remarks

This function adds interpolation commands to a path interpolation with look ahead channel. The added commands are not executed until the StartPathIntplLookahead function is called.

Commands may be added while a path interpolation with look ahead channel is executing. Doing so can modify the velocity and acceleration profiles of the path interpolation, including the velocity and acceleration profiles of point segments
that were already in the buffer. For example, adding point segments before an executing path interpolation finishes will cause the path interpolation to continue executing at the commanded velocity without decelerating until the newly added
point segments have been traversed.

Before adding point segment commands, buffer memory for path interpolation with look ahead must be allocated using the CreatePathIntplLookaheadBuffer function.

Before adding point segment commands, the path interpolation channel must be configured using the SetPathIntplLookaheadConfiguration function.

When adding more commands than maxPathIntplLookaheadAppendPoints commands to the path interpolation with look ahead channel, use the overloaded AddPathIntplLookaheadCommand function with the numCommands argument and specify all commands
with one function call. Calling the AddPathIntplLookaheadCommand function multiple times instead could cause the velocity along the path to not be ideal.

See also Path Interpolation with Look Ahead


## 继承说明 2



Source: classwmx3_api_1_1_adv_motion.html#ac8523edfc5ae96dcf32436caa647268d

Add multiple interpolation commands to a path interpolation with look ahead channel.

Parameters [in] channel The channel of the path interpolation with look ahead. The maximum number of available channels is maxPathIntplLookaheadChannel . [in] numCommands The number of commands that will be specified. This is the size of
the PathIntplLookaheadCommand array passed to the pCommand argument. This must be greater than or equal to 1. [in] pCommand A pointer to an array of PathIntplLookaheadCommand objects that contains the path interpolation with look ahead
command data.

Remarks

This function is an overloaded version of the AddPathIntplLookaheadCommand function that allows multiple PathIntplLookaheadCommand commands to be specified with one function call.

Each PathIntplLookaheadCommand can contain at most maxPathIntplLookaheadAppendPoints points. When a larger number of points needs to be added, this function should be used instead of calling AddPathIntplLookaheadCommand multiple times. The
execution time is much faster when specifying all points at once with this function.

See also Path Interpolation with Look Ahead
