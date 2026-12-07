# wmx3Api::Compensation::Set2DPitchErrorCompensation

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Compensation
Manual version: 3.6u1

Aliases:
- wmx3Api::Compensation::Set2DPitchErrorCompensation
- Set2DPitchErrorCompensation
- wmx3Api::Compensation
- WMX3APIFUNC Set2DPitchErrorCompensation(unsigned int channel, TwoDPitchErrorCompensationData *pitchErrCompData2D);
- Compensation
- WMX3APIFUNC Set2DPitchErrorCompensation(unsigned int channel, TwoDPitchErrorCompensationFreePositionData *pitchErrCompData2D);

## Signatures

```cpp
WMX3APIFUNC Set2DPitchErrorCompensation ( unsigned int channel , TwoDPitchErrorCompensationData * pitchErrCompData2D )
```

```cpp
WMX3APIFUNC Set2DPitchErrorCompensation ( unsigned int channel , TwoDPitchErrorCompensationFreePositionData * pitchErrCompData2D )
```

## Overload 1

```cpp
WMX3APIFUNC Set2DPitchErrorCompensation ( unsigned int channel , TwoDPitchErrorCompensationData * pitchErrCompData2D )
```

Source: classwmx3_api_1_1_compensation.html#ac350d737fe21dc99debf197c2005d742

Set two-dimensional (2D) pitch error compensation parameters.

Parameters [in] channel The channel to set the two-dimensional pitch error compensation parameters. Up to max2dPitchErrorCompChannel channels may be defined. [in] pitchErrCompData2D A pointer to a TwoDPitchErrorCompensationData object that
contains the two-dimensional pitch error compensation parameters.

Remarks

Two-Dimensional (2D) pitch error compensation is a more flexible and powerful version of pitch error compensation in which the offset amount is determined from the positions of two reference axes instead of just one axis. The offset is
added to the position command of either of the two reference axes or to a third axis.

If this function is called with the enable parameter set to 1, two-dimensional pitch error compensation is immediately enabled. Otherwise, if this parameter is set to 0, two-dimensional pitch error compensation can be started by calling the
Enable2DPitchErrorCompensation function.

If two-dimensional pitch error compensation is currently enabled, it must be disabled with the Disable2DPitchErrorCompensation function before the two-dimensional pitch error compensation parameters can be changed with this function.

The current offset applied by two-dimensional pitch error compensation to an axis is stored in compensation in the CoreMotionStatus structure obtained by the GetStatus function.

When two-dimensional pitch error compensation is disabled for an axis, all other two-dimensional pitch error compensation channels for which that axis is one of the reference axes are also disabled to prevent any axes from moving.

Two-dimensional pitch error compensation is automatically disabled after starting any homing operation, as the pitch error is invalid if the home position is not known.

See also Two-Dimensional (2D) Pitch Error Compensation

## Overload 2

```cpp
WMX3APIFUNC Set2DPitchErrorCompensation ( unsigned int channel , TwoDPitchErrorCompensationFreePositionData * pitchErrCompData2D )
```

Source: classwmx3_api_1_1_compensation.html#a0107c63cea95c3d7639f17228ead1ec7

Set free position two-dimensional (2D) pitch error compensation parameters.

Parameters [in] channel The channel to set the two-dimensional pitch error compensation parameters. Up to max2dPitchErrorCompChannel channels may be defined. [in] pitchErrCompData2D A pointer to a TwoDPitchErrorCompensationFreePositionData
object that contains the two-dimensional pitch error compensation parameters.

Remarks

This function is an overloaded version of the Set2DPitchErrorCompensation(unsigned int channel, TwoDPitchErrorCompensationData *pitchErrCompData2D) function that allows two-dimensional pitch error compensation to be started in free position
mode.

In free position mode, the reference axis positions of each pitch point are specified instead of the pitch intervals. This allows the spacing between pitch points to be variable.

The difference between the largest pitch position and the smallest pitch position of each reference axis must be less than or equal to max2dPitchErrorCompFreePositionRangeMultiplier times the distance between the two closest pitch positions
of that reference axis. For example, 1000, 1039, 1040, and 41000 is a valid sequence of pitch positions because the difference between the largest pitch position and the smallest pitch position (41000 - 1000 = 40000) is less than or equal
to the max2dPitchErrorCompFreePositionRangeMultiplier (40000) times the distance between the two closest pitch positions (1040 - 1039 = 1). If the difference between the largest pitch position and the smallest pitch position is too large
for either reference axis, the PitchPositionRangeTooLarge error will be returned.

Other than the way in which the pitch point positions are specified, the specifications are the same as normal (pitch interval mode) two-dimensional pitch error compensation.

If this function is called with the enable parameter set to 1, two-dimensional pitch error compensation is immediately enabled. Otherwise, if this parameter is set to 0, two-dimensional pitch error compensation can be started by calling the
Enable2DPitchErrorCompensation function.

If two-dimensional pitch error compensation is currently enabled, it must be disabled with the Disable2DPitchErrorCompensation function before the two-dimensional pitch error compensation parameters can be changed with this function.

The current offset applied by two-dimensional pitch error compensation to an axis is stored in compensation in the CoreMotionStatus structure obtained by the GetStatus function.

When two-dimensional pitch error compensation is disabled for an axis, all other two-dimensional pitch error compensation channels for which that axis is one of the reference axes are also disabled to prevent any axes from moving.

Two-dimensional pitch error compensation is automatically disabled after starting any homing operation, as the pitch error is invalid if the home position is not known.

See also Two-Dimensional (2D) Pitch Error Compensation , Free Position Mode
