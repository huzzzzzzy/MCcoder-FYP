# wmx3Api::Motion::Stop

Kind: method family
Owner: wmx3Api::Motion
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::Motion::Stop
- Stop
- wmx3Api::Motion

## Signatures

```cpp
WMX3APIFUNC Stop(int axis);
```

```cpp
WMX3APIFUNC Stop(AxisSelection *pAxisSelection);
```

```cpp
WMX3APIFUNC Stop(int axis, double dec);
```

```cpp
WMX3APIFUNC Stop(unsigned int numCommands, StopCommand *pStopCommand);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `CoreMotionApi.h` 第 2769 行，探针 `p0109`。
- `CoreMotionApi.h` 第 2770 行，探针 `p0110`。
- `CoreMotionApi.h` 第 2771 行，探针 `p0111`。
- `CoreMotionApi.h` 第 2772 行，探针 `p0112`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明 1



Source: classwmx3_api_1_1_motion.html#a72f2d9eb54f6e17d404038e5223ee358

Stop the motion of multiple axes.

Parameters [in] pAxisSelection A pointer to a AxisSelection class object that specifies the axes to stop.

This function executes the Stop function for multiple axes.

If any of the commanded axes are in an invalid state, this function will return an error but the remainder of the commanded axes will be stopped. An axis is in an invalid state if the axis servo is not on, if the axis command mode is not
Position , or if the axis is receiving or has received a new motion command to be started on the next communication cycle.


## 继承说明 2



Source: classwmx3_api_1_1_motion.html#a5f1104dad986ac278deaf35d50be6a68

Stop the motion of an axis.

Parameters [in] axis The axis to stop.

Remarks

This function stops the motion of an axis that is executing a position command, jog command, interpolation command, or home command.

This function will only stop axes running in Position command mode. To stop axes running in Velocity command mode, use the Stop function. To stop axes running in Torque command mode, use the StopTrq function.

If the axis was executing a position command or jog command, it will decelerate to rest using the profile, deceleration, and jerk deceleration parameters of the position or jog command.

If the axis was executing a home command, it will decelerate to rest using the Homing Velocity Slow Dec parameter, using a trapezoidal motion profile.

If the axis was executing an interpolation command, all interpolated axes will decelerate to rest along the composite vector of the interpolation. The profile, deceleration, and jerk deceleration parameters of the interpolation command are
used to calculate the deceleration path.

This function is unable to stop the slave axis of a synchronous control pair. To stop a slave axis, specify the master axis of the synchronous control pair (this will stop both the slave and master axes).

If the commanded axis is in Idle state, this function will return no error.

If the commanded axis is executing a command for which the deceleration cannot be obtained, the axis will be stopped using the Quick Stop Dec parameter as the deceleration, as if the ExecQuickStop function was called. This might occur if
this function is called during the first cycle of processing a new position command or override position command.


## 继承说明 3



Source: classwmx3_api_1_1_motion.html#af6cbfaa911977648f3efacf65ef1972b

Stop the motion of an axis using the specified deceleration and a trapezoidal profile.

Parameters [in] axis The axis to stop. [in] dec The deceleration to stop at.

Remarks

This function stops the motion of an axis using the specified deceleration. The axis stops using a trapezoidal profile regardless of the motion the axis was previously executing.

This function will only stop axes running in Position command mode. To stop axes running in Velocity command mode, use the Stop function. To stop axes running in Torque command mode, use the StopTrq function.

If the commanded axis is in Idle state, this function will return no error.


## 继承说明 4



Source: classwmx3_api_1_1_motion.html#a03ed575854cf84803c5d4ee44c0ef375

Stop the motion of multiple axes using the specified decelerations and trapezoidal profiles.

Parameters [in] numCommands The number of stop motions. Each stop motion commands a single axis. [in] pStopCommand A pointer to an array of objects of the StopCommand class that contain the parameters of the motion. The number of objects in
the array must be equal to numCommands. The dec values specify the deceleration at which to stop the axis in.

Remarks

This function executes the Stop function for multiple axes.

If any of the commanded axes are in an invalid state, this function will return an error but the remainder of the commanded axes will be stopped. An axis is in an invalid state if the axis servo is not on, if the axis command mode is not
Position , or if the axis is receiving or has received a new motion command to be started on the next communication cycle.
