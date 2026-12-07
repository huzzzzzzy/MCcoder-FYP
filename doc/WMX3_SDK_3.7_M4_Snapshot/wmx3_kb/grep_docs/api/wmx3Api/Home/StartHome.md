# wmx3Api::Home::StartHome

Kind: method family
Owner: wmx3Api::Home
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::Home::StartHome
- StartHome
- wmx3Api::Home

## Signatures

```cpp
WMX3APIFUNC StartHome(int axis);
```

```cpp
WMX3APIFUNC StartHome(AxisSelection *pAxisSelection);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `CoreMotionApi.h` 第 2082 行，探针 `p0197`。
- `CoreMotionApi.h` 第 2083 行，探针 `p0198`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明 1



Source: classwmx3_api_1_1_home.html#aa0982acbf506a79efc8d4b1587fd1dd8

Start homing multiple axes. The axes will search for the home positions. If found, the home position will become the zero position for that axis.

Parameters [in] pAxisSelection A pointer to an AxisSelection class object that specifies which axes to home.

Remarks

This function is an overloaded function of StartHome that starts the homing procedure for multiple axes.

See also Homing , Tutorial 4-1: Homing


## 继承说明 2



Source: classwmx3_api_1_1_home.html#ade7553a7d6b3dffe51fef36188161c69

Start homing an axis. The axis will search for the home position. If found, the home position will become the zero position for that axis.

Parameters [in] axis The axis to home.

Remarks

This function searches for the home position as described by the HomeParam parameters.

The axis to home must not be a synchronous control slave axis; if it is, this function will return an error and the axis will not be homed. To home a synchronous control pair or group, call this function with the "axis" argument set to the
master axis. Several parameters affect the homing procedure of synchronous control pairs.

When this function is called, the specified axis will always search for the home position. To return to the zero position without searching for the home position, use a motion API function such as StartPos with the target position set to 0.

The ZPulseDetectionUnsupported , TouchProbeDetectionUnsupported , HomeSwitchDetectionUnsupported , or LimitSwitchDetectionUnsupported if the appropriate signal required to complete homing is unavailable.

See also Homing , Tutorial 4-1: Homing
