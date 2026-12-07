# wmx3Api::simuApi::Simu::SetLimitSwitchNegative

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::simuApi::Simu
Manual version: 3.6u1

Aliases:
- wmx3Api::simuApi::Simu::SetLimitSwitchNegative
- SetLimitSwitchNegative
- wmx3Api::simuApi::Simu

## Signatures

```cpp
SIMUAPIFUNC SetLimitSwitchNegative ( int axis , int newStatus )
```

## Documentation

```cpp
SIMUAPIFUNC SetLimitSwitchNegative ( int axis , int newStatus )
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#a3d8f482c3b7d5238ce2d2700c5a7cdac

Set the negative limit switch state of a simulator axis.

Parameters [in] axis The axis to set. [in] newStatus The new negative limit switch status to set. 0: negative limit switch off, 1: negative limit switch on.

Remarks

The signal will be updated during the next communication cycle.
