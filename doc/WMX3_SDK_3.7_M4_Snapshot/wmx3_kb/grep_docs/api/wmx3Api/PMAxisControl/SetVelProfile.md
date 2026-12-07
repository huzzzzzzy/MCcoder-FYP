# wmx3Api::PMAxisControl::SetVelProfile

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::PMAxisControl
Manual version: 3.6u1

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
