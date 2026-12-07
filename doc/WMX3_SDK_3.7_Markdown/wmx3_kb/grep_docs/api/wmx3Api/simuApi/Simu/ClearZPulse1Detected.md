# wmx3Api::simuApi::Simu::ClearZPulse1Detected

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::simuApi::Simu

Aliases:
- wmx3Api::simuApi::Simu::ClearZPulse1Detected
- ClearZPulse1Detected
- wmx3Api::simuApi::Simu

## Signatures

```cpp
SIMUAPIFUNC ClearZPulse1Detected ( int axis )
```

## Documentation

```cpp
SIMUAPIFUNC ClearZPulse1Detected ( int axis )
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#a5e9a7839fce32654c97c7ad31f12810e

Clear the set "ZPulse 1 detected" signal for a simulator axis.

Parameters [in] axis The axis to clear.

Remarks

The signal will be updated during the next communication cycle.
