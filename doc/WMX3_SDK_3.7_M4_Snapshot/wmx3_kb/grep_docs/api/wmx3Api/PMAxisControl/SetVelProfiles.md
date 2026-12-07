# wmx3Api::PMAxisControl::SetVelProfiles

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::PMAxisControl
Manual version: 3.6u1

Aliases:
- wmx3Api::PMAxisControl::SetVelProfiles
- SetVelProfiles
- wmx3Api::PMAxisControl

## Signatures

```cpp
WMX3APIFUNC SetVelProfiles ( VelocityProfiles * pVelProfiles )
```

## Documentation

```cpp
WMX3APIFUNC SetVelProfiles ( VelocityProfiles * pVelProfiles )
```

Source: classwmx3_api_1_1_p_m_axis_control.html#a027729557ca33c994ce33750f2109169

Set the velocity profile for multiple axes.

Parameters [in] pVelProfiles A pointer to the velocity profiles.

Remarks

The velocity profile set by this function is used for position commands and velocity commands executed by the axis.
