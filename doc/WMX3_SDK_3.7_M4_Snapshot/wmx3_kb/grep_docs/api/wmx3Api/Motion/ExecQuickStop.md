# wmx3Api::Motion::ExecQuickStop

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::ExecQuickStop
- ExecQuickStop
- wmx3Api::Motion
- WMX3APIFUNC ExecQuickStop(int axis);
- Motion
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

Source: classwmx3_api_1_1_motion.html#a9a0e5140a655923c3e15479c96c34fef

Stop the motion of multiple axes using the Quick Stop Dec parameter.

Parameters [in] pAxisSelection A pointer to a AxisSelection class object that specifies the axes to stop.

Remarks

This function executes the ExecQuickStop function for multiple axes.

If any of the commanded axes are in an invalid state, this function will return an error but the remainder of the commanded axes will be stopped. An axis is in an invalid state if the axis servo is not on, if the axis command mode is not
Position , or if the axis is receiving or has received a new motion command to be started on the next communication cycle.

## Overload 2

```cpp
WMX3APIFUNC ExecQuickStop ( int axis )
```

Source: classwmx3_api_1_1_motion.html#abcdcdb7834dadebd7d9b0ef517072f7c

Stop the motion of an axis using the Quick Stop Dec parameter.

Parameters [in] axis The axis to stop.

Remarks

This function is identical to the Stop function, except the deceleration rate is set equal to the Quick Stop Dec parameter, and the motion profile is trapezoidal.

A Stop command can be overridden by a ExecQuickStop command, but not the other way around.

If the commanded axis is in Idle state, this function will return no error.
