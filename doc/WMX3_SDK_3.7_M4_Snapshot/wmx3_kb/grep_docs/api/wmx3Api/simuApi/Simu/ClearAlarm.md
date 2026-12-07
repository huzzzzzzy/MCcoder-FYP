# wmx3Api::simuApi::Simu::ClearAlarm

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::simuApi::Simu
Manual version: 3.6u1

Aliases:
- wmx3Api::simuApi::Simu::ClearAlarm
- ClearAlarm
- wmx3Api::simuApi::Simu

## Signatures

```cpp
SIMUAPIFUNC ClearAlarm ( int axis )
```

## Documentation

```cpp
SIMUAPIFUNC ClearAlarm ( int axis )
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#a61480e24ce63ea55ef897aaeaa8c524a

Clear the set alarm state for a simulator axis.

Parameters [in] axis The axis to clear.

Remarks

The signal will be updated during the next communication cycle.
