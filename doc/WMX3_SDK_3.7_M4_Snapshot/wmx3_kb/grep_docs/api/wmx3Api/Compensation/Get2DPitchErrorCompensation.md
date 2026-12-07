# wmx3Api::Compensation::Get2DPitchErrorCompensation

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Compensation
Manual version: 3.6u1

Aliases:
- wmx3Api::Compensation::Get2DPitchErrorCompensation
- Get2DPitchErrorCompensation
- WMX3APIFUNC Get2DPitchErrorCompensation(unsigned int channel, TwoDPitchErrorCompensationData *pitchErrCompData2D);
- wmx3Api::Compensation
- Compensation
- WMX3APIFUNC Get2DPitchErrorCompensation(unsigned int channel, TwoDPitchErrorCompensationFreePositionData *pitchErrCompData2D);

## Signatures

```cpp
WMX3APIFUNC Get2DPitchErrorCompensation ( unsigned int channel , TwoDPitchErrorCompensationData * pitchErrCompData2D )
```

```cpp
WMX3APIFUNC Get2DPitchErrorCompensation ( unsigned int channel , TwoDPitchErrorCompensationFreePositionData * pitchErrCompData2D )
```

## Overload 1

```cpp
WMX3APIFUNC Get2DPitchErrorCompensation ( unsigned int channel , TwoDPitchErrorCompensationData * pitchErrCompData2D )
```

Source: classwmx3_api_1_1_compensation.html#a78a61a2cb50f2491b6d4355de31b677a

Get two-dimensional (2D) pitch error compensation parameters.

Parameters [in] channel The channel to get the two-dimensional pitch error compensation parameters. Up to max2dPitchErrorCompChannel channels may be defined. [out] pitchErrCompData2D A pointer to a TwoDPitchErrorCompensationData object that
will contain the two-dimensional pitch error compensation parameters.

Remarks

This function obtains the two-dimensional pitch error compensation parameters and whether or not two-dimensional pitch error compensation is currently enabled for a two-dimensional pitch error compensation channel.

If the two-dimensional pitch error compensation parameters were specified in free position mode (with the Set2DPitchErrorCompensation(unsigned int channel, TwoDPitchErrorCompensationFreePositionData *pitchErrCompData2D) function), this
function cannot be used to read the two-dimensional pitch error compensation parameters. The overloaded Get2DPitchErrorCompensation(unsigned int channel, TwoDPitchErrorCompensationFreePositionData *pitchErrCompData2D) function must be used
instead.

In the returned TwoDPitchErrorCompensationData object, the pitchCompensationValue at indices greater than or equal to the pitchCount of each respective axis will be set to 0.

## Overload 2

```cpp
WMX3APIFUNC Get2DPitchErrorCompensation ( unsigned int channel , TwoDPitchErrorCompensationFreePositionData * pitchErrCompData2D )
```

Source: classwmx3_api_1_1_compensation.html#a903e2f449643b764789f15ab62849c4a

Get free position two-dimensional (2D) pitch error compensation parameters.

Parameters [in] channel The channel to get the two-dimensional pitch error compensation parameters. Up to max2dPitchErrorCompChannel channels may be defined. [out] pitchErrCompData2D A pointer to a TwoDPitchErrorCompensationFreePositionData
object that will contain the two-dimensional pitch error compensation parameters.

Remarks

This function obtains the two-dimensional pitch error compensation parameters and whether or not two-dimensional pitch error compensation is currently enabled for a two-dimensional pitch error compensation channel.

If the two-dimensional pitch error compensation parameters were specified in pitch interval mode (with the Set2DPitchErrorCompensation(unsigned int channel, TwoDPitchErrorCompensationData *pitchErrCompData2D) function), this function cannot
be used to read the two-dimensional pitch error compensation parameters. The overloaded Get2DPitchErrorCompensation(unsigned int channel, TwoDPitchErrorCompensationData *pitchErrCompData2D) function must be used instead.

In the returned TwoDPitchErrorCompensationData object, the pitchCompensationValue at indices greater than or equal to the pitchCount of each respective axis will be set to 0.
