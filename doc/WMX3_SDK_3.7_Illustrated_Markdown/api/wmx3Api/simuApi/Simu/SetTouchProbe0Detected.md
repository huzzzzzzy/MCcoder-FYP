# wmx3Api::simuApi::Simu::SetTouchProbe0Detected

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::simuApi::Simu

Aliases:
- wmx3Api::simuApi::Simu::SetTouchProbe0Detected
- SetTouchProbe0Detected
- wmx3Api::simuApi::Simu

## Signatures

```cpp
SIMUAPIFUNC SetTouchProbe0Detected ( int axis , int touchProbeDetectedFeedback )
```

## Documentation

```cpp
SIMUAPIFUNC SetTouchProbe0Detected ( int axis , int touchProbeDetectedFeedback )
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#a7c8cd0b2bc1509898f1c0f2762595993

Set the "touch probe 0 detected" signal and the latched touch probe 0 position feedback of a simulator axis.

Parameters [in] axis The axis to set. [in] touchProbeDetectedFeedback The latched touch probe 0 position feedback to set.

Remarks

The signal will be updated during the next communication cycle.
