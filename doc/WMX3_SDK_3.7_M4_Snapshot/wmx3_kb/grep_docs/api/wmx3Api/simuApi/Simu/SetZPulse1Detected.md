# wmx3Api::simuApi::Simu::SetZPulse1Detected

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::simuApi::Simu
Manual version: 3.6u1

Aliases:
- wmx3Api::simuApi::Simu::SetZPulse1Detected
- SetZPulse1Detected
- wmx3Api::simuApi::Simu

## Signatures

```cpp
SIMUAPIFUNC SetZPulse1Detected ( int axis , int latchedZPulseFeedback )
```

## Documentation

```cpp
SIMUAPIFUNC SetZPulse1Detected ( int axis , int latchedZPulseFeedback )
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#ad0ec854ab4533772294ae557d9d82706

Set the "ZPulse 1 detected" signal and the latched ZPulse position feedback of a simulator axis.

Parameters [in] axis The axis to set. [in] latchedZPulseFeedback The latched ZPulse 1 position feedback to set.

Remarks

The signal will be updated during the next communication cycle.
