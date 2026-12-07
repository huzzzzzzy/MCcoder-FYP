# wmx3Api::PMAxisControl::SetTrqProfiles

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::PMAxisControl

Aliases:
- wmx3Api::PMAxisControl::SetTrqProfiles
- SetTrqProfiles
- wmx3Api::PMAxisControl

## Signatures

```cpp
WMX3APIFUNC SetTrqProfiles ( TorqueProfiles * pTrqProfiles )
```

## Documentation

```cpp
WMX3APIFUNC SetTrqProfiles ( TorqueProfiles * pTrqProfiles )
```

Source: classwmx3_api_1_1_p_m_axis_control.html#a63e28feb31732fc72aa10102628c54b1

Set the torque profile for multiple axes.

Parameters [in] pTrqProfiles A pointer to the torque profiles.

Remarks

The torque profile set by this function is used for torque commands executed by the axis.
