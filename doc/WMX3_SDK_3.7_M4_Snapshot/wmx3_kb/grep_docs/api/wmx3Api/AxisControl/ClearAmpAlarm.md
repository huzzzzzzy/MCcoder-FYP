# wmx3Api::AxisControl::ClearAmpAlarm

Kind: method family
Owner: wmx3Api::AxisControl
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::AxisControl::ClearAmpAlarm
- ClearAmpAlarm
- wmx3Api::AxisControl

## Signatures

```cpp
WMX3APIFUNC ClearAmpAlarm(int axis);
```

```cpp
WMX3APIFUNC ClearAmpAlarm(AxisSelection* pAxisSelection);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `CoreMotionApi.h` 第 1331 行，探针 `p0229`。
- `CoreMotionApi.h` 第 1332 行，探针 `p0230`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明 1



Source: classwmx3_api_1_1_axis_control.html#add6e3dea38e90580f5a431767d35d73d

Clear the servo drive amp alarms on multiple axes.

Parameters [in] pAxisSelection A pointer to an AxisSelection class that specifies which axes to clear the amp alarm.

Remarks

This function is a variation of the ClearAmpAlarm function that operates on multiple axes at the same time.


## 继承说明 2



Source: classwmx3_api_1_1_axis_control.html#ab212313efbccbd4361efecbfff6e2ecb

Clear the servo drive amp alarm on the specified axis.

Parameters [in] axis The axis to clear the amp alarm.

Remarks

This function will return ErrorCode::None after sending a signal to the servo to clear the amp alarm. Even after this function returns no error, the servo may take a few cycles to clear the amp alarm, or may fail to clear the amp alarm. The
Amp Alarm status (obtained with GetStatus ) can be checked to verify whether the amp alarm has been cleared.
