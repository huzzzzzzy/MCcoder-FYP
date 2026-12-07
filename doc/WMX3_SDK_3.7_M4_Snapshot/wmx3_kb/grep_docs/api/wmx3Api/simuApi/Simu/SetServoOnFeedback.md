# wmx3Api::simuApi::Simu::SetServoOnFeedback

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::simuApi::Simu
Manual version: 3.6u1

Aliases:
- wmx3Api::simuApi::Simu::SetServoOnFeedback
- SetServoOnFeedback
- wmx3Api::simuApi::Simu

## Signatures

```cpp
SIMUAPIFUNC SetServoOnFeedback ( int axis , int newStatus )
```

## Documentation

```cpp
SIMUAPIFUNC SetServoOnFeedback ( int axis , int newStatus )
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#a3d12841087acd959e340af8f56939041

Set the value of the "servo on feedback" signal of a simulator axis.

Parameters [in] axis The axis to set. [in] newStatus The new servo on status to set. 0: servo off, 1: servo on.

Remarks

The signal will be updated during the next communication cycle.
