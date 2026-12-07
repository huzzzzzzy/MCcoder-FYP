# wmx3Api::Config::GetAlarmParam

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::GetAlarmParam
- GetAlarmParam
- WMX3APIFUNC GetAlarmParam(int axis, AlarmParam *pParam);
- wmx3Api::Config
- Config

## Signatures

```cpp
WMX3APIFUNC GetAlarmParam ( int axis , AlarmParam * pParam )
```

## Documentation

```cpp
WMX3APIFUNC GetAlarmParam ( int axis , AlarmParam * pParam )
```

Source: classwmx3_api_1_1_config.html#a4a84de835a6c87da9889c0cb2427f381

Get alarm parameter settings for an axis.

Parameters [in] axis The axis to get the alarm parameters [out] pParam A pointer to an object of the AlarmParam class that will contain the current alarm parameters of the axis.

See also Parameters - Overview
