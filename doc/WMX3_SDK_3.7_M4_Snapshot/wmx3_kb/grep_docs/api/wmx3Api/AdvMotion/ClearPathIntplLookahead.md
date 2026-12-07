# wmx3Api::AdvMotion::ClearPathIntplLookahead

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::ClearPathIntplLookahead
- ClearPathIntplLookahead
- WMX3APIFUNC ClearPathIntplLookahead(int channel);
- wmx3Api::AdvMotion

## Signatures

```cpp
WMX3APIFUNC ClearPathIntplLookahead ( int channel )
```

## Documentation

```cpp
WMX3APIFUNC ClearPathIntplLookahead ( int channel )
```

Source: classwmx3_api_1_1_adv_motion.html#af6bfdbe69317576a9e4a24c637b813ee

Clear all data for a path interpolation with look ahead channel.

Parameters [in] channel The channel of the path interpolation with look ahead. The maximum number of available channels is maxPathIntplLookaheadChannel .

Remarks

This function clears all data for a path interpolation with look ahead channel, including any existing point segment commands and statuses. Use this function if a path interpolation with look ahead channel must be reset.
