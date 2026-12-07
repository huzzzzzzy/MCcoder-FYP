# wmx3Api::Compensation::Disable2DPitchErrorCompensation

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Compensation
Manual version: 3.6u1

Aliases:
- wmx3Api::Compensation::Disable2DPitchErrorCompensation
- Disable2DPitchErrorCompensation
- WMX3APIFUNC Disable2DPitchErrorCompensation(unsigned int channel);
- wmx3Api::Compensation
- Compensation

## Signatures

```cpp
WMX3APIFUNC Disable2DPitchErrorCompensation ( unsigned int channel )
```

## Documentation

```cpp
WMX3APIFUNC Disable2DPitchErrorCompensation ( unsigned int channel )
```

Source: classwmx3_api_1_1_compensation.html#a8468df5bdc5815f79508fcdc9e2b83d1

Disable two-dimensional (2D) pitch error compensation.

Parameters [in] channel The channel to disable two-dimensional pitch error compensation. Up to max2dPitchErrorCompChannel channels may be defined.

Remarks

This function disables the specified two-dimensional pitch error compensation channel. Two-dimensional pitch error compensation can be enabled again using the Enable2DPitchErrorCompensation function.
