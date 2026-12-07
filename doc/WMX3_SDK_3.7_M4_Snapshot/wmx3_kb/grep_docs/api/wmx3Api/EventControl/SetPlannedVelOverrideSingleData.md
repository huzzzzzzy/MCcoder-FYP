# wmx3Api::EventControl::SetPlannedVelOverrideSingleData

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::SetPlannedVelOverrideSingleData
- SetPlannedVelOverrideSingleData
- WMX3APIFUNC SetPlannedVelOverrideSingleData(unsigned int channel, PlannedVelocityData sData);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC SetPlannedVelOverrideSingleData ( unsigned int channel , PlannedVelocityData sData )
```

## Documentation

```cpp
WMX3APIFUNC SetPlannedVelOverrideSingleData ( unsigned int channel , PlannedVelocityData sData )
```

Source: classwmx3_api_1_1_event_control.html#ab001662e3d0a56f46b00232d67c1494f

Set a single data point for a planned velocity override channel.

Parameters [in] channel The channel of the planned velocity override. The number of available channels is contained in the maxPveloChannel constant. [in] sData The data point as represented by a PlannedVelocityData class object.

Remarks

This function sets a single data point for a planned velocity override channel. Any data points that have been previously set by the SetPlannedVelOverrideSingleData or SetPlannedVelOverrideMultipleData functions are cleared.

See also Planned Velocity Override
