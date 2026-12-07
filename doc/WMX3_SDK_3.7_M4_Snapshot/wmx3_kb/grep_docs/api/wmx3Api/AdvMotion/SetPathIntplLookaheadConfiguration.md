# wmx3Api::AdvMotion::SetPathIntplLookaheadConfiguration

Kind: method family
Owner: wmx3Api::AdvMotion
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::AdvMotion::SetPathIntplLookaheadConfiguration
- SetPathIntplLookaheadConfiguration
- wmx3Api::AdvMotion

## Signatures

```cpp
WMX3APIFUNC SetPathIntplLookaheadConfiguration(int channel, PathIntplLookaheadConfiguration *pConfig);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `AdvancedMotionApi.h` 第 920 行，探针 `p0162`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_adv_motion.html#adfb421616886a95292cf8cab914f9caa

Set the configuration data for a path interpolation with lookahead channel.

Parameters [in] channel The channel of the path interpolation with look ahead. The maximum number of available channels is maxPathIntplLookaheadChannel . [in] pConfig A pointer to an PathIntplLookaheadConfiguration object that contains the
path interpolation with look ahead configuration data.

Remarks

This function configures a path interpolation with look ahead channel with data required for operation, such as the commanded axes and the axis velocity and acceleration limits.

This function must be called before interpolation commands can be added to the path interpolation with look ahead channel with the AddPathIntplLookaheadCommand function.

After points are added to the path interpolation with look ahead channel, the configuration cannot be changed with this function until the channel is cleared with the ClearPathIntplLookahead function or the channel buffer is freed and then
reallocated with the FreePathIntplLookaheadBuffer and CreatePathIntplLookaheadBuffer functions.

Before configuring a path interpolation with look ahead channel, buffer memory for path interpolation with look ahead must be allocated using the CreatePathIntplLookaheadBuffer function.

See also Path Interpolation with Look Ahead
