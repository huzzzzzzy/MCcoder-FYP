# wmx3Api::Compensation::EnableBacklashCompensation

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Compensation
Manual version: 3.6u1

Aliases:
- wmx3Api::Compensation::EnableBacklashCompensation
- EnableBacklashCompensation
- WMX3APIFUNC EnableBacklashCompensation(int axis);
- wmx3Api::Compensation
- Compensation

## Signatures

```cpp
WMX3APIFUNC EnableBacklashCompensation ( int axis )
```

## Documentation

```cpp
WMX3APIFUNC EnableBacklashCompensation ( int axis )
```

Source: classwmx3_api_1_1_compensation.html#a177ec3dca684b487a5cd7808fd69688a

Enable backlash compensation.

Parameters [in] axis The axis to enable backlash compensation.

Remarks

This function enables backlash compensation for an axis. Backlash compensation parameters must be set beforehand using the SetBacklashCompensation function.
