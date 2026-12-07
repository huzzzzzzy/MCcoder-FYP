# wmx3Api::Motion::Pause

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::Pause
- Pause
- wmx3Api::Motion
- WMX3APIFUNC Pause(int axis);
- Motion
- WMX3APIFUNC Pause(AxisSelection *pAxisSelection);

## Signatures

```cpp
WMX3APIFUNC Pause ( int axis )
```

```cpp
WMX3APIFUNC Pause ( AxisSelection * pAxisSelection )
```

## Overload 1

```cpp
WMX3APIFUNC Pause ( AxisSelection * pAxisSelection )
```

Source: classwmx3_api_1_1_motion.html#acac33905b1e7806cfce6637b86b71275

Pause the execution of a position command or interpolation command for multiple axes.

Parameters [in] pAxisSelection A pointer to a AxisSelection class object that specifies the axes to pause.

Remarks

This function executes Pause for multiple axes.

All specified axes must be executing a position command or interpolation command. If one or more specified axes are not executing a position command or interpolation command, then this function will return an error.

## Overload 2

```cpp
WMX3APIFUNC Pause ( int axis )
```

Source: classwmx3_api_1_1_motion.html#aff6a9531e9f219416b6f6ce4601deffd

Pause the execution of a position command or interpolation command.

Parameters [in] axis The axis to pause.

Remarks

This function pauses the execution of a position command or interpolation command for one axis. The axis will decelerate to rest at the deceleration rate that was specified for the position command or interpolation command.

For interpolation commands, all interpolating axes will decelerate to a stop. Only one of the interpolating axes needs to be specified to this function.

Once at rest, the axis will remain in the Pos or Intpl operation state.

The position command or interpolation command may be resumed after the axis is at rest, or while the axis is decelerating. To resume the axis, call the Resume function.

A paused or pausing axis may also be stopped using Stop , or be overridden by another position command function.

The Pause and Resume functions are compatible with the following motion functions:

StartPos StartMov StartLinearIntplPos StartLinearIntplMov StartCircularIntplPos StartCircularIntplMov StartHelicalIntplPos StartHelicalIntplMov StartPathIntplPos StartPathIntplMov StartPathIntpl3DPos StartPathIntpl3DMov
StartPathIntplWithRotation
