# wmx3Api::simuApi::Simu::ClearServoOnFeedback

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::simuApi::Simu
Manual version: 3.6u1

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
