# wmx3Api::simuApi::Simu::SetAlarm

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::simuApi::Simu
Manual version: 3.6u1

Aliases:
- wmx3Api::simuApi::Simu::SetAlarm
- SetAlarm
- wmx3Api::simuApi::Simu

## Signatures

```cpp
SIMUAPIFUNC SetAlarm ( int axis , int alarmCode )
```

## Documentation

```cpp
SIMUAPIFUNC SetAlarm ( int axis , int alarmCode )
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#aa57ec4bc9fa53bd2f92a51a2cdcb77c0

Set the alarm state of a simulator axis.

Parameters [in] axis The axis to set. [in] alarmCode The value of alarm code. 0: no alarm, others: alarm with set alarm code.

Remarks

The signal will be updated during the next communication cycle.
