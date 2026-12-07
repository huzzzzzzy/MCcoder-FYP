# wmx3Api::Compensation::Enable2DPitchErrorCompensation

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Compensation
Manual version: 3.6u1

Aliases:
- wmx3Api::Compensation::Enable2DPitchErrorCompensation
- Enable2DPitchErrorCompensation
- WMX3APIFUNC Enable2DPitchErrorCompensation(unsigned int channel);
- wmx3Api::Compensation
- Compensation

## Signatures

```cpp
WMX3APIFUNC Enable2DPitchErrorCompensation ( unsigned int channel )
```

## Documentation

```cpp
WMX3APIFUNC Enable2DPitchErrorCompensation ( unsigned int channel )
```

Source: classwmx3_api_1_1_compensation.html#a6457d00a30910cea313fcac7e3530422

Enable two-dimensional (2D) pitch error compensation.

Parameters [in] channel The channel to enable two-dimensional pitch error compensation. Up to max2dPitchErrorCompChannel channels may be defined.

Remarks

This function enables the specified two-dimensional pitch error compensation channel. Two-dimensional pitch error compensation parameters must be set beforehand using the SetPitchErrorCompensation function.
