# wmx3Api::AdvMotion::GetPathIntplLookaheadStatus

Kind: method family
Owner: wmx3Api::AdvMotion
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::AdvMotion::GetPathIntplLookaheadStatus
- GetPathIntplLookaheadStatus
- wmx3Api::AdvMotion

## Signatures

```cpp
WMX3APIFUNC GetPathIntplLookaheadStatus(int channel, PathIntplLookaheadStatus *pStatus);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `AdvancedMotionApi.h` 第 926 行，探针 `p0160`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_adv_motion.html#af5075ad11a22463ee1978f2e7a0a8a7f

Get the current status for a path interpolation with look ahead channel.

Parameters [in] channel The channel of the path interpolation with look ahead. The maximum number of available channels is maxPathIntplLookaheadChannel . [out] pStatus A pointer to a PathIntplLookaheadStatus class object that will contain
the status of the path interpolation with look ahead channel.

Remarks

Use this function to get the status of a path interpolation with look ahead channel.
