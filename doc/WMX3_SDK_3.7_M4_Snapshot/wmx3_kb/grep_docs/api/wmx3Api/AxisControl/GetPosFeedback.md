# wmx3Api::AxisControl::GetPosFeedback

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::AxisControl
Manual version: 3.6u1

Aliases:
- wmx3Api::AxisControl::GetPosFeedback
- GetPosFeedback
- wmx3Api::AxisControl
- WMX3APIFUNC GetPosFeedback(int axis, double *pPosition);
- AxisControl

## Signatures

```cpp
WMX3APIFUNC GetPosFeedback ( int axis , double * pPosition )
```

## Documentation

```cpp
WMX3APIFUNC GetPosFeedback ( int axis , double * pPosition )
```

Source: classwmx3_api_1_1_axis_control.html#adfd376a5d2d4fc765b8fbadb866cfa7e

Get the current cycle position feedback of the axis.

Parameters [in] axis The axis to get the position feedback. [out] pPosition A pointer that will contain the position feedback.

Remarks

This function obtains the current cycle position feedback of an axis. This value is identical to the Actual Pos status obtained with the GetStatus function.
