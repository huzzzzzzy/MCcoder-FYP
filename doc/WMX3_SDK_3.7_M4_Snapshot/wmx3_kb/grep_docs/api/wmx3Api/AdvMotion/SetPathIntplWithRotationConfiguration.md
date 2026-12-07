# wmx3Api::AdvMotion::SetPathIntplWithRotationConfiguration

Kind: method family
Owner: wmx3Api::AdvMotion
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::AdvMotion::SetPathIntplWithRotationConfiguration
- SetPathIntplWithRotationConfiguration
- wmx3Api::AdvMotion

## Signatures

```cpp
WMX3APIFUNC SetPathIntplWithRotationConfiguration(int channel, PathIntplWithRotationConfiguration *pConfig);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `AdvancedMotionApi.h` 第 910 行，探针 `p0122`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_adv_motion.html#a80642da359b68db90dc8ffa6e851b4ef

Set the configuration data for a path interpolation with rotation channel.

Parameters [in] channel The channel of the path interpolation with rotation. The maximum number of available channels is maxPathIntplWithRotationChannel . [in] pConfig A pointer to an PathIntplWithRotationConfiguration object that contains
the path interpolation with rotation configuration data.

Remarks

This function configures a path interpolation with rotation channel with data required for operation, such as the commanded axes.

This function must be called before interpolation commands can be added to the path interpolation with rotation channel with the AddPathIntplWithRotationCommand function.

Before configuring a path interpolation with rotation channel, buffer memory for path interpolation with rotation must be allocated using the CreatePathIntplWithRotationBuffer function.
