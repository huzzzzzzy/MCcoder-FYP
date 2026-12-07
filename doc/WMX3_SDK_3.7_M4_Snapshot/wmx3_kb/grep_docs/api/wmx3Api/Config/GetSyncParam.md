# wmx3Api::Config::GetSyncParam

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::GetSyncParam
- GetSyncParam
- WMX3APIFUNC GetSyncParam(int axis, SyncParam *pParam);
- wmx3Api::Config
- Config

## Signatures

```cpp
WMX3APIFUNC GetSyncParam ( int axis , SyncParam * pParam )
```

## Documentation

```cpp
WMX3APIFUNC GetSyncParam ( int axis , SyncParam * pParam )
```

Source: classwmx3_api_1_1_config.html#ab57fb0fca8415016f4d45d8d9b24277c

Get the sync parameters of the axis.

Parameters [in] axis The axis to get the sync parameters [out] pParam A pointer to an object of the SyncParam class that will contain the current sync parameters of the axis.

See also Parameters - Overview
