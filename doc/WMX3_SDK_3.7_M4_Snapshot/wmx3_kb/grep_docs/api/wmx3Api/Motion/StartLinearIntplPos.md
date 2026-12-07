# wmx3Api::Motion::StartLinearIntplPos

Kind: method family
Owner: wmx3Api::Motion
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::Motion::StartLinearIntplPos
- StartLinearIntplPos
- wmx3Api::Motion

## Signatures

```cpp
WMX3APIFUNC StartLinearIntplPos(LinearIntplCommand *pLinearIntplCommand, TriggerEvents *pTriggerEvents = NULL);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `CoreMotionApi.h` 第 2725 行，探针 `p0047`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明 1



Source: classwmx3_api_1_1_motion.html#a054d1e42b521d1eb61fc6866b0153763

Start an absolute position linear interpolation motion command.

Parameters [in] pLinearIntplCommand A pointer to an object of the LinearIntplCommand class that contains the interpolation parameters.

Remarks

This function moves any number of axes to the specified absolute target positions. The motion is interpolated so that the axes move together in a straight line.

See also Linear Interpolation


## 继承说明 3



Source: classwmx3_api_1_1_motion.html#a04c51c244f81d3201fc5ae70a8da4306

Start an absolute position triggered linear interpolation motion command with multiple trigger events.

Parameters [in] pLinearIntplCommand A pointer to an object of the LinearIntplCommand class that contains the interpolation parameters. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events.

Remarks

This function moves any number of axes to the specified absolute target positions. The motion will only begin when the specified multi-event trigger condition is satisfied. The motion is interpolated so that the axes move together in a
straight line.

See also Linear Interpolation , Trigger Events
