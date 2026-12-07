# wmx3Api::AxisControl::GetVelFeedback

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::AxisControl
Manual version: 3.6u1

Aliases:
- wmx3Api::AxisControl::GetVelFeedback
- GetVelFeedback
- wmx3Api::AxisControl
- WMX3APIFUNC GetVelFeedback(int axis, double *pVelocity);
- AxisControl

## Signatures

```cpp
WMX3APIFUNC GetVelFeedback ( int axis , double * pVelocity )
```

## Documentation

```cpp
WMX3APIFUNC GetVelFeedback ( int axis , double * pVelocity )
```

Source: classwmx3_api_1_1_axis_control.html#aa379280cad830baf9148d38c843f3d26

Get the current cycle velocity feedback of the axis.

Parameters [in] axis The axis to get the velocity feedback. [out] pVelocity A pointer that will contain the velocity feedback.

Remarks

This function obtains the current cycle velocity feedback of an axis. This value is identical to the Actual Velocity status obtained with the GetStatus function.
