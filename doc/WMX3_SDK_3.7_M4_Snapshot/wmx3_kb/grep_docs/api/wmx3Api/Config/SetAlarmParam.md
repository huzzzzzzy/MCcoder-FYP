# wmx3Api::Config::SetAlarmParam

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::SetAlarmParam
- SetAlarmParam
- WMX3APIFUNC SetAlarmParam(int axis, AlarmParam *pParam, AlarmParam *pParamError = NULL);
- wmx3Api::Config
- Config

## Signatures

```cpp
WMX3APIFUNC SetAlarmParam ( int axis , AlarmParam * pParam , AlarmParam * pParamError = NULL )
```

## Documentation

```cpp
WMX3APIFUNC SetAlarmParam ( int axis , AlarmParam * pParam , AlarmParam * pParamError = NULL )
```

Source: classwmx3_api_1_1_config.html#a4bc63969cdba56ae0215532d0ca04d81

Set alarm parameter settings for an axis.

Parameters [in] axis The axis to set the alarm parameters. [in] pParam A pointer to an object of the AlarmParam class that contains the alarm parameters to apply. [out] pParamError An optional argument that returns which parameters were
invalid. Each value inside the AlarmParam object that is passed to this argument will contain 0 if that parameter was valid and 1 if that parameter was invalid.

See also Parameters - Overview
