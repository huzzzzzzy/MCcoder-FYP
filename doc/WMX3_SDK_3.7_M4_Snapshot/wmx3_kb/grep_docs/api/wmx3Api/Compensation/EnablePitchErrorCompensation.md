# wmx3Api::Compensation::EnablePitchErrorCompensation

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Compensation
Manual version: 3.6u1

Aliases:
- wmx3Api::Compensation::EnablePitchErrorCompensation
- EnablePitchErrorCompensation
- WMX3APIFUNC EnablePitchErrorCompensation(int axis);
- wmx3Api::Compensation
- Compensation

## Signatures

```cpp
WMX3APIFUNC EnablePitchErrorCompensation ( int axis )
```

## Documentation

```cpp
WMX3APIFUNC EnablePitchErrorCompensation ( int axis )
```

Source: classwmx3_api_1_1_compensation.html#a6bfff19303b60e06c21b639840ae01b2

Enable pitch error compensation.

Parameters [in] axis The axis to enable pitch error compensation.

Remarks

This function enables pitch error compensation for an axis. Pitch error compensation parameters must be set beforehand using the SetPitchErrorCompensation function.
