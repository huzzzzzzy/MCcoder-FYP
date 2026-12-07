# wmx3Api::Compensation::DisablePitchErrorCompensation

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Compensation
Manual version: 3.6u1

Aliases:
- wmx3Api::Compensation::DisablePitchErrorCompensation
- DisablePitchErrorCompensation
- WMX3APIFUNC DisablePitchErrorCompensation(int axis);
- wmx3Api::Compensation
- Compensation

## Signatures

```cpp
WMX3APIFUNC DisablePitchErrorCompensation ( int axis )
```

## Documentation

```cpp
WMX3APIFUNC DisablePitchErrorCompensation ( int axis )
```

Source: classwmx3_api_1_1_compensation.html#a6f722628e6d8440f311150b9ac0412f1

Disable pitch error compensation.

Parameters [in] axis The axis to disable pitch error compensation.

Remarks

This function disables pitch error compensation for an axis. Pitch error compensation can be enabled again using the EnablePitchErrorCompensation function.
