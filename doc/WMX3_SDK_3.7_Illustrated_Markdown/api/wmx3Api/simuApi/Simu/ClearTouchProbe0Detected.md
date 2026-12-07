# wmx3Api::simuApi::Simu::ClearTouchProbe0Detected

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::simuApi::Simu

Aliases:
- wmx3Api::simuApi::Simu::ClearTouchProbe0Detected
- ClearTouchProbe0Detected
- wmx3Api::simuApi::Simu

## Signatures

```cpp
SIMUAPIFUNC ClearTouchProbe0Detected ( int axis )
```

## Documentation

```cpp
SIMUAPIFUNC ClearTouchProbe0Detected ( int axis )
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#acdb2f8f8877f2abef6cec54645654197

Clear the set "touch probe 0 detected signal" for a simulator axis.

Parameters [in] axis The axis to clear.

Remarks

The signal will be updated during the next communication cycle.
