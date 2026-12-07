# wmx3Api::simuApi::Simu::ClearTouchProbe1Detected

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::simuApi::Simu

Aliases:
- wmx3Api::simuApi::Simu::ClearTouchProbe1Detected
- ClearTouchProbe1Detected
- wmx3Api::simuApi::Simu

## Signatures

```cpp
SIMUAPIFUNC ClearTouchProbe1Detected ( int axis )
```

## Documentation

```cpp
SIMUAPIFUNC ClearTouchProbe1Detected ( int axis )
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#ad8ad27941274ee588f5d7cbd85681441

Clear the set "touch probe 1 detected signal" for a simulator axis.

Parameters [in] axis The axis to clear.

Remarks

The signal will be updated during the next communication cycle.
