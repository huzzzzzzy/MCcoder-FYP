# wmx3Api::Compensation::GetPitchErrorCompensationAtPosition

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Compensation
Manual version: 3.6u1

Aliases:
- wmx3Api::Compensation::GetPitchErrorCompensationAtPosition
- GetPitchErrorCompensationAtPosition
- WMX3APIFUNC GetPitchErrorCompensationAtPosition(int axis, double pos, double *pCompensation);
- wmx3Api::Compensation
- Compensation

## Signatures

```cpp
WMX3APIFUNC GetPitchErrorCompensationAtPosition ( int axis , double pos , double * pCompensation )
```

## Documentation

```cpp
WMX3APIFUNC GetPitchErrorCompensationAtPosition ( int axis , double pos , double * pCompensation )
```

Source: classwmx3_api_1_1_compensation.html#a932d0d6392f2490271722b478f41103a

Obtain the pitch error compensation amount at the specified position.

Parameters [in] axis The axis to get the pitch error compensation amount. [in] pos The position to get the pitch error compensation amount at. [out] pCompensation A pointer to a double type variable that returns the pitch error compensation
amount at the specified position.

Remarks

This function returns the pitch error compensation amount that would be applied if the axis is at the specified position.

Even if pitch error compensation is disabled, this function returns the pitch error compensation amount based on the last set pitch error compensation data.
