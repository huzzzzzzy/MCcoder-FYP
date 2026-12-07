# wmx3Api::AdvMotion::ClearPathIntplWithRotation

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::AdvMotion

Aliases:
- wmx3Api::AdvMotion::ClearPathIntplWithRotation
- ClearPathIntplWithRotation
- WMX3APIFUNC ClearPathIntplWithRotation(int channel);
- wmx3Api::AdvMotion

## Signatures

```cpp
WMX3APIFUNC ClearPathIntplWithRotation ( int channel )
```

## Documentation

```cpp
WMX3APIFUNC ClearPathIntplWithRotation ( int channel )
```

Source: classwmx3_api_1_1_adv_motion.html#a36878e5a97495ef7ade03138d7ff7083

Clear all data for a path interpolation with rotation channel.

Parameters [in] channel The channel of the path interpolation with rotation. The maximum number of available channels is maxPathIntplWithRotationChannel .

Remarks

This function clears all data for a path interpolation with rotation channel, including any existing point segment commands and configuration settings. Use this function if a path interpolation with rotation channel must be reset.
