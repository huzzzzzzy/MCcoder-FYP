# wmx3Api::Config::SetAbsoluteEncoderHomeOffset

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::SetAbsoluteEncoderHomeOffset
- SetAbsoluteEncoderHomeOffset
- WMX3APIFUNC SetAbsoluteEncoderHomeOffset(int axis, double offset);
- wmx3Api::Config
- Config

## Signatures

```cpp
WMX3APIFUNC SetAbsoluteEncoderHomeOffset ( int axis , double offset )
```

## Documentation

```cpp
WMX3APIFUNC SetAbsoluteEncoderHomeOffset ( int axis , double offset )
```

Source: classwmx3_api_1_1_config.html#ac6563b00a5db97f119052524620a1f5c

Set the absolute encoder home offset for an axis.

This function sets the Absolute Encoder Home Offset parameter.

Parameters [in] axis The axis to set the absolute encoder home offset. [in] offset The specified absolute encoder home offset.

See also Tutorial 4-5: Absolute encoders
