# wmx3Api::Config::GetAbsoluteEncoderMode

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::GetAbsoluteEncoderMode
- GetAbsoluteEncoderMode
- WMX3APIFUNC GetAbsoluteEncoderMode(int axis, bool *pEnable);
- wmx3Api::Config
- Config

## Signatures

```cpp
WMX3APIFUNC GetAbsoluteEncoderMode ( int axis , bool * pEnable )
```

## Documentation

```cpp
WMX3APIFUNC GetAbsoluteEncoderMode ( int axis , bool * pEnable )
```

Source: classwmx3_api_1_1_config.html#ac87b0246c245db1bde2ad2a677502e65

Get the absolute encoder mode of an axis.

This function gets the Absolute Encoder Mode parameter.

Parameters [in] axis The axis to get the absolute encoder mode. [out] pEnable A pointer to a bool variable that will contain the absolute encoder mode.

See also Tutorial 4-5: Absolute encoders
