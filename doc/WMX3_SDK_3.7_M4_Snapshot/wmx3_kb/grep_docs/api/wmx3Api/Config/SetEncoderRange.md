# wmx3Api::Config::SetEncoderRange

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::SetEncoderRange
- SetEncoderRange
- wmx3Api::Config
- Config

## Signatures

```cpp
WMX3APIFUNC SetEncoderRange ( int axis , bool enable , int encoderRangeLow , int encoderRangeHigh )
```

## Documentation

```cpp
WMX3APIFUNC SetEncoderRange ( int axis , bool enable , int encoderRangeLow , int encoderRangeHigh )
```

Source: classwmx3_api_1_1_config.html#ae9323b360b8185eeb3d110f2ff022324

Set the encoder range mode and encoder range for an axis.

This function sets the Encoder Range Mode , Encoder Range Low , and Encoder Range High parameters.

Parameters [in] axis The axis to set the encoder range mode and encoder range. [in] enable The specified encoder range mode. [in] encoderRangeLow The specified encoder range low. [in] encoderRangeHigh The specified encoder range high.
