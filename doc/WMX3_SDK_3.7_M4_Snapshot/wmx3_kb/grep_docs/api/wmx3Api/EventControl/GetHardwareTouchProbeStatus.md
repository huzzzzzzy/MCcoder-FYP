# wmx3Api::EventControl::GetHardwareTouchProbeStatus

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::GetHardwareTouchProbeStatus
- GetHardwareTouchProbeStatus
- WMX3APIFUNC GetHardwareTouchProbeStatus(int axis, HardwareTouchProbeStatus *pStatus);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC GetHardwareTouchProbeStatus ( int axis , HardwareTouchProbeStatus * pStatus )
```

## Documentation

```cpp
WMX3APIFUNC GetHardwareTouchProbeStatus ( int axis , HardwareTouchProbeStatus * pStatus )
```

Source: classwmx3_api_1_1_event_control.html#ad4c472be83f631a1141b9d83f1150d84

Get parameters and current state of the hardware touch probe of an axis.

Parameters [in] axis The axis of the hardware touch probe. [out] pStatus A pointer to a HardwareTouchProbeStatus class object that contains the parameters and current state of the hardware touch probe.
