# wmx3Api::Compensation::Get2DPitchErrorCompensationAtPosition

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Compensation
Manual version: 3.6u1

Aliases:
- wmx3Api::Compensation::Get2DPitchErrorCompensationAtPosition
- Get2DPitchErrorCompensationAtPosition
- WMX3APIFUNC Get2DPitchErrorCompensationAtPosition(unsigned int channel, double refPos1, double refPos2, double *pCompensation);
- wmx3Api::Compensation
- Compensation

## Signatures

```cpp
WMX3APIFUNC Get2DPitchErrorCompensationAtPosition ( unsigned int channel , double refPos1 , double refPos2 , double * pCompensation )
```

## Documentation

```cpp
WMX3APIFUNC Get2DPitchErrorCompensationAtPosition ( unsigned int channel , double refPos1 , double refPos2 , double * pCompensation )
```

Source: classwmx3_api_1_1_compensation.html#ad90176884dca93b317afc48217982938

Obtain the two-dimensional (2D) pitch error compensation amount at the specified position.

Parameters [in] channel The channel to get the two-dimensional pitch error compensation amount. Up to max2dPitchErrorCompChannel channels may be defined. [in] refPos1 The position of the first reference axis to get the two-dimensional pitch
error compensation amount at. [in] refPos2 The position of the second reference axis to get the two-dimensional pitch error compensation amount at. [out] pCompensation A pointer to a double type variable that returns the two-dimensional
pitch error compensation amount at the specified reference axis positions.

Remarks

This function returns the two-dimensional pitch error compensation amount that would be applied if the reference axes are at the specified positions.

Even if two-dimensional pitch error compensation is disabled, this function returns the two-dimensional pitch error compensation amount based on the last set two-dimensional pitch error compensation data.
