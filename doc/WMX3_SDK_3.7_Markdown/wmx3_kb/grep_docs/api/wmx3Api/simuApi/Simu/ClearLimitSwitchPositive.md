# wmx3Api::simuApi::Simu::ClearLimitSwitchPositive

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::simuApi::Simu

Aliases:
- wmx3Api::simuApi::Simu::ClearLimitSwitchPositive
- ClearLimitSwitchPositive
- wmx3Api::simuApi::Simu

## Signatures

```cpp
SIMUAPIFUNC ClearLimitSwitchPositive ( int axis )
```

## Documentation

```cpp
SIMUAPIFUNC ClearLimitSwitchPositive ( int axis )
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#a4e1ded5e7841526a20846f34d55c173c

Clear the set positive limit switch state for a simulator axis.

Parameters [in] axis The axis to clear.

Remarks

The signal will be updated during the next communication cycle.
