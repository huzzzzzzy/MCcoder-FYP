# wmx3Api::PMAxisControl::GetPosFeedback

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::PMAxisControl

Aliases:
- wmx3Api::PMAxisControl::GetPosFeedback
- GetPosFeedback
- wmx3Api::PMAxisControl

## Signatures

```cpp
WMX3APIFUNC GetPosFeedback ( int axis , long * pPosition )
```

## Documentation

```cpp
WMX3APIFUNC GetPosFeedback ( int axis , long * pPosition )
```

Source: classwmx3_api_1_1_p_m_axis_control.html#a3abb8538bd6dbf1bc2829f7638d4c472

Get the current cycle position feedback of the axis.

Parameters [in] axis The axis to get the position feedback. [out] pPosition A pointer that will contain the position feedback.

Remarks

This function obtains the current cycle position feedback of an axis. This value is identical to the actualPos status obtained with the GetStatus function.
