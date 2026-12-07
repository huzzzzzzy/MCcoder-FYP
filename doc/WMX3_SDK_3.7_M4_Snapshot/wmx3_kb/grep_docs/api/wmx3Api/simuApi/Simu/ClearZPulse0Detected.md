# wmx3Api::simuApi::Simu::ClearZPulse0Detected

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::simuApi::Simu
Manual version: 3.6u1

Aliases:
- wmx3Api::simuApi::Simu::ClearZPulse0Detected
- ClearZPulse0Detected
- wmx3Api::simuApi::Simu

## Signatures

```cpp
SIMUAPIFUNC ClearZPulse0Detected ( int axis )
```

## Documentation

```cpp
SIMUAPIFUNC ClearZPulse0Detected ( int axis )
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#ac0a9ee56ff60d8dcfbac72c62cae2061

Clear the set "ZPulse 0 detected" signal for a simulator axis.

Parameters [in] axis The axis to clear.

Remarks

The signal will be updated during the next communication cycle.
