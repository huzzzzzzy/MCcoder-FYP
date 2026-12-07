# wmx3Api::simuApi::Simu::ClearServoOnFeedback

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::simuApi::Simu

Aliases:
- wmx3Api::simuApi::Simu::ClearServoOnFeedback
- ClearServoOnFeedback
- wmx3Api::simuApi::Simu

## Signatures

```cpp
SIMUAPIFUNC ClearServoOnFeedback ( int axis )
```

## Documentation

```cpp
SIMUAPIFUNC ClearServoOnFeedback ( int axis )
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#a6b4d2640ea68886b91210719d373773c

Clear the set "servo on feedback" signal for a simulator axis.

Parameters [in] axis The axis to clear.

Remarks

The signal will be updated during the next communication cycle.
