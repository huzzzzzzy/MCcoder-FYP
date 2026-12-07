# wmx3Api::PMAxisControl::GetVelCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::PMAxisControl
Manual version: 3.6u1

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
