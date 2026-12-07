# wmx3Api::Log::GetApiLogStatus

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Log
Manual version: 3.6u1

Aliases:
- wmx3Api::Log::GetApiLogStatus
- GetApiLogStatus
- WMX3APIFUNC GetApiLogStatus(ApiLogStatus* pStatus);
- wmx3Api::Log
- Log

## Signatures

```cpp
WMX3APIFUNC GetApiLogStatus ( ApiLogStatus * pStatus )
```

## Documentation

```cpp
WMX3APIFUNC GetApiLogStatus ( ApiLogStatus * pStatus )
```

Source: classwmx3_api_1_1_log.html#ae2c8d4279ac2479ce47a49b553bb1afb

Get the current status of the API log.

Parameters [out] pStatus A pointer to an ApiLogStatus class object that will contain the current status of the API log.

Remarks

This function gets the current status of the API log. This function can be called periodically to monitor the API log state.
