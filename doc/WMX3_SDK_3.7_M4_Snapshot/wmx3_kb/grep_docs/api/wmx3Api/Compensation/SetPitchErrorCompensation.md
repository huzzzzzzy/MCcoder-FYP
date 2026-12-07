# wmx3Api::Compensation::SetPitchErrorCompensation

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Compensation
Manual version: 3.6u1

Aliases:
- wmx3Api::Compensation::SetPitchErrorCompensation
- SetPitchErrorCompensation
- wmx3Api::Compensation
- WMX3APIFUNC SetPitchErrorCompensation(int axis, PitchErrorCompensationData *pitchErrCompData);
- Compensation
- WMX3APIFUNC SetPitchErrorCompensation(int axis, PitchErrorCompensationFreePositionData *pitchErrCompData);

## Signatures

```cpp
WMX3APIFUNC SetPitchErrorCompensation ( int axis , PitchErrorCompensationData * pitchErrCompData )
```

```cpp
WMX3APIFUNC SetPitchErrorCompensation ( int axis , PitchErrorCompensationFreePositionData * pitchErrCompData )
```

## Overload 1

```cpp
WMX3APIFUNC SetPitchErrorCompensation ( int axis , PitchErrorCompensationData * pitchErrCompData )
```

Source: classwmx3_api_1_1_compensation.html#aa3225f99bd6ca271156b0f4568603494

Set pitch error compensation parameters.

Parameters [in] axis The axis to set the pitch error compensation parameters. [in] pitchErrCompData A pointer to a PitchErrorCompensationData object that contains the pitch error compensation parameters.

Remarks

In pitch error compensation, offsets are defined at regularly spaced points along the axis. When the axis command position is at one of these points, the corresponding offset is added to the command position.

If this function is called with the enable parameter set to 1, pitch error compensation is immediately enabled. Otherwise, if this parameter is set to 0, pitch error compensation can be started by calling the EnablePitchErrorCompensation
function.

If pitch error compensation is currently enabled, it must be disabled with the DisablePitchErrorCompensation function before the pitch error compensation parameters can be changed with this function.

The current offset applied by pitch error compensation is stored in compensation in the CoreMotionStatus structure obtained by the GetStatus function.

Pitch error compensation is automatically disabled after starting any homing operation, as the pitch error is invalid if the home position is not known.

See also Pitch Error Compensation

## Overload 2

```cpp
WMX3APIFUNC SetPitchErrorCompensation ( int axis , PitchErrorCompensationFreePositionData * pitchErrCompData )
```

Source: classwmx3_api_1_1_compensation.html#a6f50800926f3fd93bd3cb2896e13f429

Set free position mode pitch error compensation parameters.

Parameters [in] axis The axis to set the pitch error compensation parameters. [in] pitchErrCompData A pointer to a PitchErrorCompensationFreePositionData object that contains the pitch error compensation parameters.

Remarks

This function is an overloaded version of the SetPitchErrorCompensation(int axis, PitchErrorCompensationData *pitchErrCompData) function that allows pitch error compensation to be started in free position mode.

In free position mode, the position of each pitch point is specified instead of the pitch interval. This allows the spacing between pitch points to be variable.

The difference between the largest pitch position and the smallest pitch position must be less than or equal to maxPitchErrorCompFreePositionRangeMultiplier times the distance between the two closest pitch positions. For example, 1000,
1039, 1040, and 41000 is a valid sequence of pitch positions because the difference between the largest pitch position and the smallest pitch position (41000 - 1000 = 40000) is less than or equal to the
maxPitchErrorCompFreePositionRangeMultiplier (40000) times the distance between the two closest pitch positions (1040 - 1039 = 1). If the difference between the largest pitch position and the smallest pitch position is too large, the
PitchPositionRangeTooLarge error will be returned.

Other than the way in which the pitch point positions are specified, the specifications are the same as normal (pitch interval mode) pitch error compensation.

If this function is called with the enable parameter set to 1, pitch error compensation is immediately enabled. Otherwise, if this parameter is set to 0, pitch error compensation can be started by calling the EnablePitchErrorCompensation
function.

If pitch error compensation is currently enabled, it must be disabled with the DisablePitchErrorCompensation function before the pitch error compensation parameters can be changed with this function.

The current offset applied by pitch error compensation is stored in compensation in the CoreMotionStatus structure obtained by the GetStatus function.

Pitch error compensation is automatically disabled after starting any homing operation, as the pitch error is invalid if the home position is not known.

See also Pitch Error Compensation , Free Position Mode
