# wmx3Api::PMAxisControl::GetVelCommand

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::PMAxisControl

Aliases:
- wmx3Api::PMAxisControl::GetVelCommand
- GetVelCommand
- wmx3Api::PMAxisControl

## Signatures

```cpp
WMX3APIFUNC GetVelCommand ( int axis , long * pVelocity )
```

## Documentation

```cpp
WMX3APIFUNC GetVelCommand ( int axis , long * pVelocity )
```

Source: classwmx3_api_1_1_p_m_axis_control.html#aef5059dd6d32418c30cbba18839f17ea

Get the current cycle velocity command of the axis.

Parameters [in] axis The axis to get the velocity command. [out] pVelocity A pointer that will contain the velocity command.

Remarks

This function obtains the current cycle velocity command of an axis. This value is identical to the velocityCmd status obtained with the GetStatus function.
