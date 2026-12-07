# wmx3Api::simuApi::Simu::ClearHomeSwitch

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::simuApi::Simu

Aliases:
- wmx3Api::simuApi::Simu::ClearHomeSwitch
- ClearHomeSwitch
- wmx3Api::simuApi::Simu

## Signatures

```cpp
SIMUAPIFUNC ClearHomeSwitch ( int axis )
```

## Documentation

```cpp
SIMUAPIFUNC ClearHomeSwitch ( int axis )
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#abe50c6d07cefe01301b4817e0007986f

Clear the set home switch state for a simulator axis.

Parameters [in] axis The axis to clear.

Remarks

The signal will be updated during the next communication cycle.
