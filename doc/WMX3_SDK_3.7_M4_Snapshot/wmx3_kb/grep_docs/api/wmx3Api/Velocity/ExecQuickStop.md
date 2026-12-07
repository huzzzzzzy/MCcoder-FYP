# wmx3Api::Velocity::ExecQuickStop

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Velocity
Manual version: 3.6u1

Aliases:
- wmx3Api::Velocity::ExecQuickStop
- ExecQuickStop
- wmx3Api::Velocity
- WMX3APIFUNC ExecQuickStop(int axis);
- Velocity
- WMX3APIFUNC ExecQuickStop(AxisSelection *pAxisSelection);

## Signatures

```cpp
WMX3APIFUNC ExecQuickStop ( int axis )
```

```cpp
WMX3APIFUNC ExecQuickStop ( AxisSelection * pAxisSelection )
```

## Overload 1

```cpp
WMX3APIFUNC ExecQuickStop ( AxisSelection * pAxisSelection )
```

Source: classwmx3_api_1_1_velocity.html#a9a0e5140a655923c3e15479c96c34fef

Stop the motion of multiple axes executing velocity commands using the quick stop deceleration system parameter.

Parameters [in] pAxisSelection A pointer to an AxisSelection class object that specifies the axes to stop.

Remarks

This function executes the ExecQuickStop function for multiple axes.

If any of the commanded axes are in an invalid state, this function will return an error but the remainder of the commanded axes will be stopped. An axis is in an invalid state if the axis servo is not on, if the axis command mode is not
Velocity , or if the axis is receiving or has received a new motion command to be started on the next communication cycle.

This function uses the Quick Stop Dec parameter to decelerate the axis to a stop.

## Overload 2

```cpp
WMX3APIFUNC ExecQuickStop ( int axis )
```

Source: classwmx3_api_1_1_velocity.html#abcdcdb7834dadebd7d9b0ef517072f7c

Stop the motion of an axis executing a velocity command using the quick stop deceleration system parameter.

Parameters [in] axis The axis to stop.

Remarks

This function stops the motion of an axis executing a velocity command.

This function will only stop axes running in Velocity command mode. To stop axes running in Position command mode, use the ExecQuickStop function. To stop axes running in Torque command mode, use the StopTrq function.

If the commanded axis is in Idle state, this function will return no error.

This function uses the Quick Stop Dec parameter to decelerate the axis to a stop.
