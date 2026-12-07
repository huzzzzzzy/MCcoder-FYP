# wmx3Api::Config::SetSingleTurn

Kind: method family
Owner: wmx3Api::Config
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::Config::SetSingleTurn
- SetSingleTurn
- wmx3Api::Config

## Signatures

```cpp
WMX3APIFUNC SetSingleTurn(int axis, bool enable, unsigned int encoderCount);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `CoreMotionApi.h` 第 1878 行，探针 `p0094`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_config.html#a6953515720a712e9a485b7199b9bae67

Set the single turn mode and single turn encoder count of an axis.

This function sets the Single Turn Mode and Single Turn Encoder Count parameters.

Parameters [in] axis The axis to set the single turn mode and encoder count. [in] enable If FALSE, single turn mode will be disabled for the axis. If TRUE, single turn mode will be enabled for the axis. [in] encoderCount If single turn mode
is enabled, the number of encoder counts (pulses) in one turn.

See also Tutorial 4-4: Single turn
