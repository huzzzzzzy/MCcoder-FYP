# wmx3Api::Config::SetAxisParam

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::SetAxisParam
- SetAxisParam
- wmx3Api::Config
- WMX3APIFUNC SetAxisParam(AxisParam *pParam, AxisParam *pParamError = NULL);
- Config
- WMX3APIFUNC SetAxisParam(int axis, AxisParam *pParam, AxisParam *pParamError = NULL);

## Signatures

```cpp
WMX3APIFUNC SetAxisParam ( AxisParam * pParam , AxisParam * pParamError = NULL )
```

```cpp
WMX3APIFUNC SetAxisParam ( int axis , AxisParam * pParam , AxisParam * pParamError = NULL )
```

## Overload 1

```cpp
WMX3APIFUNC SetAxisParam ( AxisParam * pParam , AxisParam * pParamError = NULL )
```

Source: classwmx3_api_1_1_config.html#a197cb725fbc30f67bc3a664d3be5f335

Set axis parameters for all axes.

Axis parameters are parameters that are defined in the AxisParam class.

Parameters [in] pParam A pointer to an object of the AxisParam class that contains the parameter settings to set. [out] pParamError An optional argument that returns which parameters were invalid. Each value inside the AxisParam object that
is passed to this argument will contain 0 if that parameter was valid and 1 if that parameter was invalid.

See also Parameters - Overview

## Overload 2

```cpp
WMX3APIFUNC SetAxisParam ( int axis , AxisParam * pParam , AxisParam * pParamError = NULL )
```

Source: classwmx3_api_1_1_config.html#a57c704834d76e3efdf2d169ea1976599

Set axis parameters for a single axis.

Axis parameters are parameters that are defined in the AxisParam class.

Parameters [in] axis The axis to set the parameters. [in] pParam A pointer to an object of the AxisParam class that contains the parameter settings to set. Although this object contains parameter settings for every axis, only the parameters
of the specified axis will be applied. [out] pParamError An optional argument that returns which parameters were invalid. Each value inside the AxisParam object that is passed to this argument will contain 0 if that parameter was valid and
1 if that parameter was invalid. Only the parameter values corresponding to the specified axis will be modified this way.

See also Parameters - Overview
