# wmx3Api::Config::SetSyncParam

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::SetSyncParam
- SetSyncParam
- WMX3APIFUNC SetSyncParam(int axis, SyncParam *pParam, SyncParam *pParamError = NULL);
- wmx3Api::Config
- Config

## Signatures

```cpp
WMX3APIFUNC SetSyncParam ( int axis , SyncParam * pParam , SyncParam * pParamError = NULL )
```

## Documentation

```cpp
WMX3APIFUNC SetSyncParam ( int axis , SyncParam * pParam , SyncParam * pParamError = NULL )
```

Source: classwmx3_api_1_1_config.html#a368437d55b55de86e140d84c995394fc

Set sync parameter settings for an axis.

Parameters [in] axis The axis to set the sync parameters. [in] pParam A pointer to an object of the SyncParam class that contains the sync parameters to apply. [out] pParamError An optional argument that returns which parameters were
invalid. Each value inside the SyncParam object that is passed to this argument will contain 0 if that parameter was valid and 1 if that parameter was invalid.

See also Parameters - Overview
