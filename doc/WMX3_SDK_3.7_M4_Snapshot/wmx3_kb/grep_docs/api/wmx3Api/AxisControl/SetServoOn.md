# wmx3Api::AxisControl::SetServoOn

Kind: method family
Owner: wmx3Api::AxisControl
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::AxisControl::SetServoOn
- SetServoOn
- wmx3Api::AxisControl

## Signatures

```cpp
WMX3APIFUNC SetServoOn(int axis, bool newStatus, unsigned int waitTimeMilliseconds = 0);
```

```cpp
WMX3APIFUNC SetServoOn(AxisSelection* pAxisSelection, bool newStatus, unsigned int waitTimeMilliseconds = 0);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `CoreMotionApi.h` 第 1329 行，探针 `p0237`。
- `CoreMotionApi.h` 第 1330 行，探针 `p0238`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明 1



Source: classwmx3_api_1_1_axis_control.html#aca978e0b1d118c9a41ce04a187a3c843

Turn multiple servo drives in the servo network on or off.

Parameters [in] pAxisSelection A pointer to an AxisSelection class that specifies which axes to turn on or off. [in] newStatus 1: Turn on the servo, 0: Turn off the servo

Remarks

This function is a variation of the SetServoOn function that operates on multiple axes at the same time.


## 继承说明 2



Source: classwmx3_api_1_1_axis_control.html#ae1be0f391446117d353eea5cc3d92af0

Turn a servo drive in the servo network on or off.

Parameters [in] axis The axis of the servo drive to turn on or off. [in] newStatus 1: Turn on the servo, 0: Turn off the servo

Remarks

This function will return ErrorCode::None after sending a signal to the servo to turn on or off. Even after this function returns no error, the servo may take a few cycles to turn on or off, or may fail to turn on or off. The Servo On
status (obtained with GetStatus ) should be checked to verify that the axis servo has turned on or off before continuing with operations that require the servo to be on or off.
