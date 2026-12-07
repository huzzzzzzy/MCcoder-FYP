# wmx3Api::simuApi::Simu::SetZPulse0Detected

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::simuApi::Simu
Manual version: 3.6u1

Aliases:
- wmx3Api::simuApi::Simu::SetZPulse0Detected
- SetZPulse0Detected
- wmx3Api::simuApi::Simu

## Signatures

```cpp
SIMUAPIFUNC SetZPulse0Detected ( int axis , int latchedZPulseFeedback )
```

## Documentation

```cpp
SIMUAPIFUNC SetZPulse0Detected ( int axis , int latchedZPulseFeedback )
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#a0d319f403e8cb8b69f66d24a613156b9

Set the "ZPulse 0 detected" signal and the latched ZPulse position feedback of a simulator axis.

Parameters [in] axis The axis to set. [in] latchedZPulseFeedback The latched ZPulse 0 position feedback to set.

Remarks

The signal will be updated during the next communication cycle.
