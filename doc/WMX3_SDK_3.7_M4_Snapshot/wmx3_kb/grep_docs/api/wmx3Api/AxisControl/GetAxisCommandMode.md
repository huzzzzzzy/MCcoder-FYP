# wmx3Api::AxisControl::GetAxisCommandMode

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::AxisControl
Manual version: 3.6u1

Aliases:
- wmx3Api::AxisControl::GetAxisCommandMode
- GetAxisCommandMode
- WMX3APIFUNC GetAxisCommandMode(int axis, AxisCommandMode::T *pMode);
- wmx3Api::AxisControl
- AxisControl

## Signatures

```cpp
WMX3APIFUNC GetAxisCommandMode ( int axis , AxisCommandMode::T * pMode )
```

## Documentation

```cpp
WMX3APIFUNC GetAxisCommandMode ( int axis , AxisCommandMode::T * pMode )
```

Source: classwmx3_api_1_1_axis_control.html#a5a45509e11d9cab05c7b968a391088d3

Get the command mode of the axis.

Parameters [in] axis The axis to get the command mode. [out] pMode A pointer to a AxisCommandMode variable that will contain the command mode of the axis.

Remarks

This function obtains that current AxisCommandMode of an axis. This value is identical to the Axis Command Mode status obtained with the GetStatus function.

See also Tutorial 3-7: Axis modes
