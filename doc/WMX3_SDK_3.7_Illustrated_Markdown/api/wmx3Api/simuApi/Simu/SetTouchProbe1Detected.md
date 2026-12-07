# wmx3Api::simuApi::Simu::SetTouchProbe1Detected

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::simuApi::Simu

Aliases:
- wmx3Api::simuApi::Simu::SetTouchProbe1Detected
- SetTouchProbe1Detected
- wmx3Api::simuApi::Simu

## Signatures

```cpp
SIMUAPIFUNC SetTouchProbe1Detected ( int axis , int touchProbeDetectedFeedback )
```

## Documentation

```cpp
SIMUAPIFUNC SetTouchProbe1Detected ( int axis , int touchProbeDetectedFeedback )
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#a711864497eab02bf3a43f23e91c9dd9d

Set the "touch probe 1 detected" signal and the latched touch probe 1 position feedback of a simulator axis.

Parameters [in] axis The axis to set. [in] touchProbeDetectedFeedback The latched touch probe 1 position feedback to set.

Remarks

The signal will be updated during the next communication cycle.
