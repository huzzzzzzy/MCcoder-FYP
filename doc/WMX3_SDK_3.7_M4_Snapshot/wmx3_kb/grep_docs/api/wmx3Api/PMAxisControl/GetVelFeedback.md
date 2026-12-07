# wmx3Api::PMAxisControl::GetVelFeedback

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::PMAxisControl
Manual version: 3.6u1

Aliases:
- wmx3Api::PMAxisControl::GetVelFeedback
- GetVelFeedback
- wmx3Api::PMAxisControl

## Signatures

```cpp
WMX3APIFUNC GetVelFeedback ( int axis , long * pVelocity )
```

## Documentation

```cpp
WMX3APIFUNC GetVelFeedback ( int axis , long * pVelocity )
```

Source: classwmx3_api_1_1_p_m_axis_control.html#ab2f1f186c0330c1b06336a79bebf50fc

Get the current cycle velocity feedback of the axis.

Parameters [in] axis The axis to get the velocity feedback. [out] pVelocity A pointer that will contain the velocity feedback.

Remarks

This function obtains the current cycle velocity feedback of an axis. This value is identical to the actualVelocity status obtained with the GetStatus function.
