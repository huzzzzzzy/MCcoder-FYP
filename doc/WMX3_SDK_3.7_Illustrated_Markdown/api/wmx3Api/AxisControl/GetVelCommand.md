# wmx3Api::AxisControl::GetVelCommand

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::AxisControl

Aliases:
- wmx3Api::AxisControl::GetVelCommand
- GetVelCommand
- wmx3Api::AxisControl
- WMX3APIFUNC GetVelCommand(int axis, double *pVelocity);
- AxisControl

## Signatures

```cpp
WMX3APIFUNC GetVelCommand ( int axis , double * pVelocity )
```

## Documentation

```cpp
WMX3APIFUNC GetVelCommand ( int axis , double * pVelocity )
```

Source: classwmx3_api_1_1_axis_control.html#a409bc937f8c10ddc31b74ec67010b534

Get the current cycle velocity command of the axis.

Parameters [in] axis The axis to get the velocity command. [out] pVelocity A pointer that will contain the velocity command.

Remarks

This function obtains the current cycle velocity command of an axis. This value is identical to the Velocity Cmd status obtained with the GetStatus function.
