# wmx3Api::PMAxisControl::SetHomeProfile

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::PMAxisControl
Manual version: 3.6u1

Aliases:
- wmx3Api::PMAxisControl::SetHomeProfile
- SetHomeProfile
- wmx3Api::PMAxisControl

## Signatures

```cpp
WMX3APIFUNC SetHomeProfile ( HomeProfile * pHomeProfile )
```

## Documentation

```cpp
WMX3APIFUNC SetHomeProfile ( HomeProfile * pHomeProfile )
```

Source: classwmx3_api_1_1_p_m_axis_control.html#a0be1956b9b0b08986182b62bd5b24b83

Set the home profile.

Parameters [in] pHomeProfile A pointer to the home profile.

Remarks

The home profile set by this function is used for home commands executed by the axis.
