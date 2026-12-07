# wmx3Api::Compensation::GetPitchErrorCompensation

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Compensation
Manual version: 3.6u1

Aliases:
- wmx3Api::Compensation::GetPitchErrorCompensation
- GetPitchErrorCompensation
- wmx3Api::Compensation
- WMX3APIFUNC GetPitchErrorCompensation(int axis, PitchErrorCompensationData *pitchErrCompData);
- Compensation
- WMX3APIFUNC GetPitchErrorCompensation(int axis, PitchErrorCompensationFreePositionData *pitchErrCompData);

## Signatures

```cpp
WMX3APIFUNC GetPitchErrorCompensation ( int axis , PitchErrorCompensationData * pitchErrCompData )
```

```cpp
WMX3APIFUNC GetPitchErrorCompensation ( int axis , PitchErrorCompensationFreePositionData * pitchErrCompData )
```

## Overload 1

```cpp
WMX3APIFUNC GetPitchErrorCompensation ( int axis , PitchErrorCompensationData * pitchErrCompData )
```

Source: classwmx3_api_1_1_compensation.html#abafc3a255d252e97b30cebdc7499e3f0

Get pitch error compensation parameters.

Parameters [in] axis The axis to get the pitch error compensation parameters. [out] pitchErrCompData A pointer to a PitchErrorCompensationData object that will contain the pitch error compensation parameters.

Remarks

This function obtains the pitch error compensation parameters and whether or not pitch error compensation is enabled for an axis.

If the pitch error compensation parameters were specified in free position mode (with the SetPitchErrorCompensation(int axis, PitchErrorCompensationFreePositionData *pitchErrCompData) function), this function cannot be used to read the
pitch error compensation parameters. The overloaded GetPitchErrorCompensation(int axis, PitchErrorCompensationFreePositionData *pitchErrCompData) function must be used instead.

## Overload 2

```cpp
WMX3APIFUNC GetPitchErrorCompensation ( int axis , PitchErrorCompensationFreePositionData * pitchErrCompData )
```

Source: classwmx3_api_1_1_compensation.html#af7c515db04b7cf3d33b2fb061af73bb4

Get free position mode pitch error compensation parameters.

Parameters [in] axis The axis to get the pitch error compensation parameters. [out] pitchErrCompData A pointer to a PitchErrorCompensationFreePositionData object that will contain the pitch error compensation parameters.

Remarks

This function obtains the free position mode pitch error compensation parameters and whether or not pitch error compensation is enabled for an axis.

If the pitch error compensation parameters were specified in pitch interval mode (with the SetPitchErrorCompensation(int axis, PitchErrorCompensationData *pitchErrCompData) function), this function cannot be used to read the pitch error
compensation parameters. The overloaded GetPitchErrorCompensation(int axis, PitchErrorCompensationData *pitchErrCompData) function must be used instead.
