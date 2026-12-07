# wmx3Api::PMAxisControl::SetVelProfile

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::PMAxisControl

Aliases:
- wmx3Api::PMAxisControl::SetVelProfile
- SetVelProfile
- wmx3Api::PMAxisControl

## Signatures

```cpp
WMX3APIFUNC SetVelProfile ( VelocityProfile * pVelProfile )
```

## Documentation

```cpp
WMX3APIFUNC SetVelProfile ( VelocityProfile * pVelProfile )
```

Source: classwmx3_api_1_1_p_m_axis_control.html#af8e502e72bb8e9ef06b174e5a5bfb810

Set the velocity profile.

Parameters [in] pVelProfile A pointer to the velocity profile.

Remarks

The velocity profile set by this function is used for position commands and velocity commands executed by the axis.
