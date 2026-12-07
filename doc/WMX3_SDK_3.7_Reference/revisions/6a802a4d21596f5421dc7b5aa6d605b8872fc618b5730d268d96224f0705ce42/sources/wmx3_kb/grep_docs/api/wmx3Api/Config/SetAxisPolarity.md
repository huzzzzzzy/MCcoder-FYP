# wmx3Api::Config::SetAxisPolarity

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::Config

Aliases:
- wmx3Api::Config::SetAxisPolarity
- SetAxisPolarity
- WMX3APIFUNC SetAxisPolarity(int axis, char polarity);
- wmx3Api::Config
- Config

## Signatures

```cpp
WMX3APIFUNC SetAxisPolarity ( int axis , char polarity )
```

## Documentation

```cpp
WMX3APIFUNC SetAxisPolarity ( int axis , char polarity )
```

Source: classwmx3_api_1_1_config.html#ab0ca68c0743e7bed5772291a8475815f

Set the axis polarity for an axis.

This function sets the Axis Polarity parameter.

Parameters [in] axis The axis to set the axis polarity. [in] polarity If set to 1, the polarity is normal; if set to -1, the axis polarity will be reversed (the physical axis will move in the opposite direction).
