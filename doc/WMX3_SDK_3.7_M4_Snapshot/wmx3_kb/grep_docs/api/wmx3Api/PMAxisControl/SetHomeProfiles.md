# wmx3Api::PMAxisControl::SetHomeProfiles

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::PMAxisControl
Manual version: 3.6u1

Aliases:
- wmx3Api::PMAxisControl::SetHomeProfiles
- SetHomeProfiles
- wmx3Api::PMAxisControl

## Signatures

```cpp
WMX3APIFUNC SetHomeProfiles ( HomeProfiles * pHomeProfiles )
```

## Documentation

```cpp
WMX3APIFUNC SetHomeProfiles ( HomeProfiles * pHomeProfiles )
```

Source: classwmx3_api_1_1_p_m_axis_control.html#a167cea70c1d836aefa50742faa7faafb

Set the home profile for multiple axes.

Parameters [in] pHomeProfiles A pointer to the home profiles.

Remarks

The home profile set by this function is used for home commands executed by the axis.
