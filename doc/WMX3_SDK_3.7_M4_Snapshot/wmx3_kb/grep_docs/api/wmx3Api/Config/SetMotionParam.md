# wmx3Api::Config::SetMotionParam

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::SetMotionParam
- SetMotionParam
- WMX3APIFUNC SetMotionParam(int axis, MotionParam *pParam, MotionParam *pParamError = NULL);
- wmx3Api::Config
- Config

## Signatures

```cpp
WMX3APIFUNC SetMotionParam ( int axis , MotionParam * pParam , MotionParam * pParamError = NULL )
```

## Documentation

```cpp
WMX3APIFUNC SetMotionParam ( int axis , MotionParam * pParam , MotionParam * pParamError = NULL )
```

Source: classwmx3_api_1_1_config.html#aa57816d1ab63f171849c7953baa6a067

Set motion parameter settings for an axis.

Parameters [in] axis The axis to set the motion parameters. [in] pParam A pointer to an object of the MotionParam class that contains the motion parameters to apply. [out] pParamError An optional argument that returns which parameters were
invalid. Each value inside the MotionParam object that is passed to this argument will contain 0 if that parameter was valid and 1 if that parameter was invalid.

See also Parameters - Overview
