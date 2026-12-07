# wmx3Api::Config::SetLimitParam

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::SetLimitParam
- SetLimitParam
- WMX3APIFUNC SetLimitParam(int axis, LimitParam *pParam, LimitParam *pParamError = NULL);
- wmx3Api::Config
- Config

## Signatures

```cpp
WMX3APIFUNC SetLimitParam ( int axis , LimitParam * pParam , LimitParam * pParamError = NULL )
```

## Documentation

```cpp
WMX3APIFUNC SetLimitParam ( int axis , LimitParam * pParam , LimitParam * pParamError = NULL )
```

Source: classwmx3_api_1_1_config.html#ac93853c382fd1e737a82595a6d4572d4

Set limit parameter settings for an axis.

Parameters [in] axis The axis to set the limit parameters. [in] pParam A pointer to an object of the LimitParam class that contains the limit parameters to apply. [out] pParamError An optional argument that returns which parameters were
invalid. Each value inside the LimitParam object that is passed to this argument will contain 0 if that parameter was valid and 1 if that parameter was invalid.

See also Parameters - Overview
