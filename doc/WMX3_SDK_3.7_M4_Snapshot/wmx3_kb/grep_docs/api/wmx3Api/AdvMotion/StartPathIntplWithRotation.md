# wmx3Api::AdvMotion::StartPathIntplWithRotation

Kind: method family
Owner: wmx3Api::AdvMotion
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::AdvMotion::StartPathIntplWithRotation
- StartPathIntplWithRotation
- wmx3Api::AdvMotion

## Signatures

```cpp
WMX3APIFUNC StartPathIntplWithRotation(int channel, TriggerEvents *pTriggerEvents = NULL);
```

```cpp
WMX3APIFUNC StartPathIntplWithRotation(int channel, const PathIntplWithRotationStartOptions& startOpts, TriggerEvents *pTriggerEvents = NULL);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `AdvancedMotionApi.h` 第 912 行，探针 `p0132`。
- `AdvancedMotionApi.h` 第 913 行，探针 `p0133`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明 1



Source: classwmx3_api_1_1_adv_motion.html#a6a6e2baef07552c1a7dd251aae1458c7

Execute motion for a path interpolation with rotation channel.

Parameters [in] channel The channel of the path interpolation with rotation. The maximum number of available channels is maxPathIntplWithRotationChannel .

Remarks

This function moves the axes of a path interpolation with rotation channel to the end of the path, using the configuration parameters set for the path interpolation with rotation channel.

If a path interpolation with rotation is executed partway, and then a commanded axis is moved using a different function, this function will return an error. If the path interpolation with rotation is stopped with another function such as
ExecQuickStop , this function will return an error. In this case, the path must be reset by calling ClearPathIntplWithRotation and then the path must be defined again.

Point segment commands must be added to the path interpolation with rotation channel using the AddPathIntplWithRotationCommand function before this function is called. This function can be executed as long as the path contains at least one
point segment.

See also Path Interpolation with Rotation


## 继承说明 3



Source: classwmx3_api_1_1_adv_motion.html#afb12039cc5c7218ebe2f7dda84095e4e

Execute triggered motion for a path interpolation with rotation channel with multiple trigger events. The motion starts when the trigger condition is satisfied.

Parameters [in] channel The channel of the path interpolation with rotation. The maximum number of available channels is maxPathIntplWithRotationChannel . [in] pTriggerEvents A pointer to an TriggerEvents object that defines the trigger
events.

Remarks

This function is similar to StartPathIntplWithRotation(int channel) , except the path interpolation will start executing after the specified multi-event trigger condition is satisfied.

See also Path Interpolation with Rotation , Trigger Events

