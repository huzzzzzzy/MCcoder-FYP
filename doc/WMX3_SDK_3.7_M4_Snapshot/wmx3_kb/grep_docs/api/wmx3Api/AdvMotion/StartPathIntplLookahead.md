# wmx3Api::AdvMotion::StartPathIntplLookahead

Kind: method family
Owner: wmx3Api::AdvMotion
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::AdvMotion::StartPathIntplLookahead
- StartPathIntplLookahead
- wmx3Api::AdvMotion

## Signatures

```cpp
WMX3APIFUNC StartPathIntplLookahead(int channel);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `AdvancedMotionApi.h` 第 923 行，探针 `p0164`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_adv_motion.html#af960e594c5b70eca6e428191c1a2f546

Start the motion for a path interpolation with look ahead channel.

Parameters [in] channel The channel of the path interpolation with look ahead. The maximum number of available channels is maxPathIntplLookaheadChannel .

Remarks

Point segment commands must be added to the path interpolation with look ahead channel using the AddPathIntplLookaheadCommand function before this function is called. This function can be executed as long as the path contains at least one
point segment.

See also Path Interpolation with Look Ahead
