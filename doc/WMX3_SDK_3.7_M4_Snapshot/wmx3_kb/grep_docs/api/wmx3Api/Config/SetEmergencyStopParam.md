# wmx3Api::Config::SetEmergencyStopParam

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::SetEmergencyStopParam
- SetEmergencyStopParam
- WMX3APIFUNC SetEmergencyStopParam(EmergencyStopParam *pParam, EmergencyStopParam *pParamError = NULL);
- wmx3Api::Config
- Config

## Signatures

```cpp
WMX3APIFUNC SetEmergencyStopParam ( EmergencyStopParam * pParam , EmergencyStopParam * pParamError = NULL )
```

## Documentation

```cpp
WMX3APIFUNC SetEmergencyStopParam ( EmergencyStopParam * pParam , EmergencyStopParam * pParamError = NULL )
```

Source: classwmx3_api_1_1_config.html#ac8bf789fe300cf3e113043224547f811

Set emergency stop parameters.

Parameters [in] pParam A pointer to an object of the EmergencyStopParam class that contains the emergency stop parameters to apply. [out] pParamError An optional argument that returns which parameters were invalid. Each value inside the
EmergencyStopParam object that is passed to this argument will contain 0 if that parameter was valid and 1 if that parameter was invalid.

See also Parameters - Overview
