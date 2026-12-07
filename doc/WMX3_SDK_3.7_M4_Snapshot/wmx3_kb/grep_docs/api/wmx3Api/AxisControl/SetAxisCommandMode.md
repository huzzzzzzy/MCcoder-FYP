# wmx3Api::AxisControl::SetAxisCommandMode

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::AxisControl
Manual version: 3.6u1

Aliases:
- wmx3Api::AxisControl::SetAxisCommandMode
- SetAxisCommandMode
- WMX3APIFUNC SetAxisCommandMode(int axis, AxisCommandMode::T mode);
- wmx3Api::AxisControl
- AxisControl
- WMX3APIFUNC SetAxisCommandMode(AxisSelection* axisSel, AxisCommandMode::T mode);

## Signatures

```cpp
WMX3APIFUNC SetAxisCommandMode ( int axis , AxisCommandMode::T mode )
```

```cpp
WMX3APIFUNC SetAxisCommandMode ( AxisSelection * pAxisSelection , AxisCommandMode::T mode )
```

## Overload 1

```cpp
WMX3APIFUNC SetAxisCommandMode ( AxisSelection * pAxisSelection , AxisCommandMode::T mode )
```

Source: classwmx3_api_1_1_axis_control.html#abbc66ba58d51f84d99b7487451f9455e

Set the command mode of multiple axes.

Parameters [in] pAxisSelection A pointer to an AxisSelection class that specifies which axes to set the command mode. [in] mode The command mode to set the axis to.

Remarks

This function is a variation of the SetAxisCommandMode function that operates on multiple axes at the same time.

This function will change the command mode of the specified axes in sequence, starting from the smallest axis number. If the command mode of an axis cannot be changed (for example, because the axis is not in Idle operation state), this
function will return an error and abort changing the command mode of subsequent axes, but the command modes of earlier axes will remain changed.

See also Tutorial 3-7: Axis modes

## Overload 2

```cpp
WMX3APIFUNC SetAxisCommandMode ( int axis , AxisCommandMode::T mode )
```

Source: classwmx3_api_1_1_axis_control.html#acd32dcc23c2148ba4c0c8eeb2e603a21

Set the command mode of the axis.

Parameters [in] axis The axis to set the command mode. [in] mode The command mode to set the axis to.

Remarks

The AxisCommandMode of an axis determines how the axis is commanded. An axis operating in Position mode will be controlled by position, an axis operating in Velocity mode will be controlled by velocity, and an axis operating in Torque mode
will be controlled by torque. Most motion commands can only be executed by an axis in a particular mode.

The axis command mode can only be changed while the axis is in the Idle operation state or when the engine is not communicating with the axes (the engine is not in Communicating state). Calling this function while the axis is not in Idle
operation state will cause the NotIdleState error to be returned.

See also Tutorial 3-7: Axis modes
