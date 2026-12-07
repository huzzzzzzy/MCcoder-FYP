# wmx3Api::EventControl::GetPlannedVelOverrideStatus

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::GetPlannedVelOverrideStatus
- GetPlannedVelOverrideStatus
- WMX3APIFUNC GetPlannedVelOverrideStatus(unsigned int channel, PlannedVelocityStatus *pStatus);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC GetPlannedVelOverrideStatus ( unsigned int channel , PlannedVelocityStatus * pStatus )
```

## Documentation

```cpp
WMX3APIFUNC GetPlannedVelOverrideStatus ( unsigned int channel , PlannedVelocityStatus * pStatus )
```

Source: classwmx3_api_1_1_event_control.html#a3675cb4bcfe0f38f458d7172160d7aa5

Get the state of a planned velocity override channel.

Parameters [in] channel The channel of the planned velocity override. The number of available channels is contained in the maxPveloChannel constant. [out] pStatus A pointer to a PlannedVelocityStatus class object that contains the state of
the planned velocity override channel.
