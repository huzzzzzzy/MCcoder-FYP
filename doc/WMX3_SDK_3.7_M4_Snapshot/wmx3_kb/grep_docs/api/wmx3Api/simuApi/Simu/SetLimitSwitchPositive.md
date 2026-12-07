# wmx3Api::simuApi::Simu::SetLimitSwitchPositive

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::simuApi::Simu
Manual version: 3.6u1

Aliases:
- wmx3Api::simuApi::Simu::SetLimitSwitchPositive
- SetLimitSwitchPositive
- wmx3Api::simuApi::Simu

## Signatures

```cpp
SIMUAPIFUNC SetLimitSwitchPositive ( int axis , int newStatus )
```

## Documentation

```cpp
SIMUAPIFUNC SetLimitSwitchPositive ( int axis , int newStatus )
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#a905b98985b5865248fbea9c64c373cee

Set the positive limit switch state of a simulator axis.

Parameters [in] axis The axis to set. [in] newStatus The new positive limit switch status to set. 0: positive limit switch off, 1: positive limit switch on.

Remarks

The signal will be updated during the next communication cycle.
