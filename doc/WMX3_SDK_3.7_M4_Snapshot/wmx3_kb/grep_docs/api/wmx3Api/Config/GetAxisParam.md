# wmx3Api::Config::GetAxisParam

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::GetAxisParam
- GetAxisParam
- wmx3Api::Config
- WMX3APIFUNC GetAxisParam(AxisParam *pParam);
- Config
- WMX3APIFUNC GetAxisParam(int axis, AxisParam *pParam);

## Signatures

```cpp
WMX3APIFUNC GetAxisParam ( AxisParam * pParam )
```

```cpp
WMX3APIFUNC GetAxisParam ( int axis , AxisParam * pParam )
```

## Overload 1

```cpp
WMX3APIFUNC GetAxisParam ( AxisParam * pParam )
```

Source: classwmx3_api_1_1_config.html#a303ab71eb914d2fe1d6277a82bfb49e2

Get axis parameters for all axes.

Axis parameters are parameters that are defined in the AxisParam class.

Parameters [out] pParam A pointer to an object of the AxisParam class that will contain the current parameter settings.

See also Parameters - Overview

## Overload 2

```cpp
WMX3APIFUNC GetAxisParam ( int axis , AxisParam * pParam )
```

Source: classwmx3_api_1_1_config.html#a4670edb2eb12ca609bc2292b67c3356e

Get axis parameters for a single axis.

Axis parameters are parameters that are defined in the AxisParam class.

Parameters [in] axis The axis to get the parameters. [out] pParam A pointer to an object of the AxisParam class that will contain the current parameter settings. Although this object contains parameter settings for every axis, only the
parameter values corresponding to the specified axis will be modified by this function.

See also Parameters - Overview
