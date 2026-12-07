# wmx3Api::Config::GetMotionParam

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::Config

Aliases:
- wmx3Api::Config::GetMotionParam
- GetMotionParam
- WMX3APIFUNC GetMotionParam(int axis, MotionParam *pParam);
- wmx3Api::Config
- Config

## Signatures

```cpp
WMX3APIFUNC GetMotionParam ( int axis , MotionParam * pParam )
```

## Documentation

```cpp
WMX3APIFUNC GetMotionParam ( int axis , MotionParam * pParam )
```

Source: classwmx3_api_1_1_config.html#aa5e3282c995c7fd47d3be85cbcc87be6

Get motion parameter settings for an axis.

Parameters [in] axis The axis to get the motion parameters [out] pParam A pointer to an object of the MotionParam class that will contain the current motion parameters of the axis.

See also Parameters - Overview
