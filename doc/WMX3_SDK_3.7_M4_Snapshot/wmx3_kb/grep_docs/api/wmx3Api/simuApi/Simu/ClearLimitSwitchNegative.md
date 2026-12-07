# wmx3Api::simuApi::Simu::ClearLimitSwitchNegative

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::simuApi::Simu
Manual version: 3.6u1

Aliases:
- wmx3Api::simuApi::Simu::ClearLimitSwitchNegative
- ClearLimitSwitchNegative
- wmx3Api::simuApi::Simu

## Signatures

```cpp
SIMUAPIFUNC ClearLimitSwitchNegative ( int axis )
```

## Documentation

```cpp
SIMUAPIFUNC ClearLimitSwitchNegative ( int axis )
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#ae3375b03cca039a9ab7dbb28f9f4e795

Clear the set negative limit switch state for a simulator axis.

Parameters [in] axis The axis to clear.

Remarks

The signal will be updated during the next communication cycle.
