# wmx3Api::AdvMotion::StopPathIntplLookahead

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::StopPathIntplLookahead
- StopPathIntplLookahead
- wmx3Api::AdvMotion
- WMX3APIFUNC StopPathIntplLookahead(int channel);

## Signatures

```cpp
WMX3APIFUNC StopPathIntplLookahead ( int channel )
```

## Documentation

```cpp
WMX3APIFUNC StopPathIntplLookahead ( int channel )
```

Source: classwmx3_api_1_1_adv_motion.html#a18003f8208e8046852f16cd406566e12

Stop the motion for a path interpolation with look ahead channel.

Parameters [in] channel The channel of the path interpolation with look ahead. The maximum number of available channels is maxPathIntplLookaheadChannel .

Remarks

This function stops the motion for a path interpolation with look ahead channel. The axes will decelerate along the commanded path using the compositeAcc specified for the path interpolation.

After the axes stop, the path interpolation can be resumed by calling the StartPathIntplLookahead function again. The velocity and acceleration profiles along the path will be recalculated.
