# wmx3Api::Velocity::ExecTimedStop

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Velocity
Manual version: 3.6u1

Aliases:
- wmx3Api::Velocity::ExecTimedStop
- ExecTimedStop
- wmx3Api::Velocity
- WMX3APIFUNC ExecTimedStop(int axis, double timeMilliseconds);
- Velocity
- WMX3APIFUNC ExecTimedStop(AxisSelection *pAxisSelection, double timeMilliseconds);
- WMX3APIFUNC ExecTimedStop(unsigned int numCommands, TimeCommand *pTimeCommand);

## Signatures

```cpp
WMX3APIFUNC ExecTimedStop ( int axis , double timeMilliseconds )
```

```cpp
WMX3APIFUNC ExecTimedStop ( AxisSelection * pAxisSelection , double timeMilliseconds )
```

```cpp
WMX3APIFUNC ExecTimedStop ( unsigned int numCommands , TimeCommand * pTimeCommand )
```

## Overload 1

```cpp
WMX3APIFUNC ExecTimedStop ( AxisSelection * pAxisSelection , double timeMilliseconds )
```

Source: classwmx3_api_1_1_velocity.html#a6db05451aba123bf5308bc38fab7ac8b

Stop multiple axes that are currently in motion in the specified amount of time using a trapezoidal profile.

Parameters [in] pAxisSelection A pointer to a AxisSelection class object that specifies the axes to stop. [in] timeMilliseconds The time in milliseconds to stop the axis in.

Remarks

This function executes the ExecTimedStop function for multiple axes. One stop time is specified for all axes.

If any of the commanded axes are in an invalid state, this function will return an error but the remainder of the commanded axes will be stopped. An axis is in an invalid state if the axis servo is not on, if the axis command mode is not
Velocity , or if the axis is receiving or has received a new motion command to be started on the next communication cycle.

## Overload 2

```cpp
WMX3APIFUNC ExecTimedStop ( int axis , double timeMilliseconds )
```

Source: classwmx3_api_1_1_velocity.html#a1153e73f0dc38da8dea5a0373cf2e9e0

Stop an axis that is currently in motion in the specified amount of time using a trapezoidal profile.

Parameters [in] axis The axis to stop. [in] timeMilliseconds The time in milliseconds to stop the axis in.

Remarks

This function is identical to the Stop function, except the deceleration rate is set so that the axis stops in the specified time, and the motion profile is trapezoidal.

If the commanded axis is in Idle state, this function will return no error.

## Overload 3

```cpp
WMX3APIFUNC ExecTimedStop ( unsigned int numCommands , TimeCommand * pTimeCommand )
```

Source: classwmx3_api_1_1_velocity.html#a373c4e5bfc411fe66351e6bc39be07ed

Stop multiple axes that are currently in motion in the specified amounts of time using a trapezoidal profile.

Parameters [in] numCommands The number of stop motions. Each stop motion commands a single axis. [in] pTimeCommand A pointer to an array of objects of the TimeCommand class that contain the parameters of the motion. The number of objects in
the array must be equal to numCommands. The timeMilliseconds values specify the time in milliseconds to stop the axis in.

Remarks

This function executes the ExecTimedStop function for multiple axes. A separate stop time is specified for each axis.

If any of the commanded axes are in an invalid state, this function will return an error but the remainder of the commanded axes will be stopped. An axis is in an invalid state if the axis servo is not on, if the axis command mode is not
Velocity , or if the axis is receiving or has received a new motion command to be started on the next communication cycle.
