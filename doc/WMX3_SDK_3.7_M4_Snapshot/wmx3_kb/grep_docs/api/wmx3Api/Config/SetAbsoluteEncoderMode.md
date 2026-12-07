# wmx3Api::Config::SetAbsoluteEncoderMode

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::SetAbsoluteEncoderMode
- SetAbsoluteEncoderMode
- WMX3APIFUNC SetAbsoluteEncoderMode(int axis, bool enable);
- wmx3Api::Config
- Config

## Signatures

```cpp
WMX3APIFUNC SetAbsoluteEncoderMode ( int axis , bool enable )
```

## Documentation

```cpp
WMX3APIFUNC SetAbsoluteEncoderMode ( int axis , bool enable )
```

Source: classwmx3_api_1_1_config.html#a69c09c80aa853292d999c6d05d2deb5f

Set the absolute encoder mode for an axis.

This function sets the Absolute Encoder Mode parameter.

Parameters [in] axis The axis to set the absolute encoder mode. [in] enable If FALSE, absolute encoder mode will be disabled for the axis. If TRUE, absolute encoder mode will be enabled for the axis.

See also Tutorial 4-5: Absolute encoders
