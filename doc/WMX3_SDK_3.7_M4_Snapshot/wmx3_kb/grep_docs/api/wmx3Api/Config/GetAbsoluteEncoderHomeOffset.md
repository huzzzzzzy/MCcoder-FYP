# wmx3Api::Config::GetAbsoluteEncoderHomeOffset

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::GetAbsoluteEncoderHomeOffset
- GetAbsoluteEncoderHomeOffset
- WMX3APIFUNC GetAbsoluteEncoderHomeOffset(int axis, double *pOffset);
- wmx3Api::Config
- Config

## Signatures

```cpp
WMX3APIFUNC GetAbsoluteEncoderHomeOffset ( int axis , double * pOffset )
```

## Documentation

```cpp
WMX3APIFUNC GetAbsoluteEncoderHomeOffset ( int axis , double * pOffset )
```

Source: classwmx3_api_1_1_config.html#a5c27417e22a44263263182925b48e69a

Get the absolute encoder home offset of an axis.

This function gets the Absolute Encoder Home Offset parameter.

Parameters [in] axis The axis to get the absolute encoder home offset. [out] pOffset A pointer to a double variable that will contain the absolute encoder home offset.

See also Tutorial 4-5: Absolute encoders
