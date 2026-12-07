# wmx3Api::Velocity::Stop

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Velocity
Manual version: 3.6u1

Aliases:
- wmx3Api::Velocity::Stop
- Stop
- wmx3Api::Velocity
- WMX3APIFUNC Stop(int axis);
- Velocity
- WMX3APIFUNC Stop(AxisSelection *pAxisSelection);

## Signatures

```cpp
WMX3APIFUNC Stop ( int axis )
```

```cpp
WMX3APIFUNC Stop ( AxisSelection * pAxisSelection )
```

## Overload 1

```cpp
WMX3APIFUNC Stop ( AxisSelection * pAxisSelection )
```

Source: classwmx3_api_1_1_velocity.html#a72f2d9eb54f6e17d404038e5223ee358

Stop the motion of multiple axes executing velocity commands.

Parameters [in] pAxisSelection A pointer to an AxisSelection class object that specifies the axes to stop.

Remarks

This function executes the Stop function for multiple axes.

If any of the commanded axes are in an invalid state, this function will return an error but the remainder of the commanded axes will be stopped. An axis is in an invalid state if the axis servo is not on, if the axis command mode is not
Velocity , or if the axis is receiving or has received a new motion command to be started on the next communication cycle.

## Overload 2

```cpp
WMX3APIFUNC Stop ( int axis )
```

Source: classwmx3_api_1_1_velocity.html#a5f1104dad986ac278deaf35d50be6a68

Stop the motion of an axis executing a velocity command.

Parameters [in] axis The axis to stop.

Remarks

This function stops the motion of an axis executing a velocity command.

This function will only stop axes running in Velocity command mode. To stop axes running in Position command mode, use the Stop function. To stop axes running in Torque command mode, use the StopTrq function.

If the commanded axis is in Idle state, this function will return no error.

If the commanded axis is executing a velocity command but the deceleration cannot be obtained, the axis will be stopped using the Quick Stop Dec parameter as the deceleration, as if the ExecQuickStop function was called. This might occur if
this function is called during the first cycle of processing a new velocity command or override velocity command.
