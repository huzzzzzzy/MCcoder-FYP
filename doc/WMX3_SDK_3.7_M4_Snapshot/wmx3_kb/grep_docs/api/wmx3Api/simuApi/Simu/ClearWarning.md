# wmx3Api::simuApi::Simu::ClearWarning

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::simuApi::Simu
Manual version: 3.6u1

Aliases:
- wmx3Api::simuApi::Simu::ClearWarning
- ClearWarning
- wmx3Api::simuApi::Simu

## Signatures

```cpp
SIMUAPIFUNC ClearWarning ( int axis )
```

## Documentation

```cpp
SIMUAPIFUNC ClearWarning ( int axis )
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#a7930437e0b0f1242967cd350bc78dbb6

Clear the set warning state for a simulator axis.

Parameters [in] axis The axis to clear.

Remarks

The signal will be updated during the next communication cycle.
