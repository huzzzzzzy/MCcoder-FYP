# wmx3Api::EventControl::SetPlannedVelOverrideMultipleData

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::SetPlannedVelOverrideMultipleData
- SetPlannedVelOverrideMultipleData
- WMX3APIFUNC SetPlannedVelOverrideMultipleData(unsigned int channel, int count, PlannedVelocityData *pMData);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC SetPlannedVelOverrideMultipleData ( unsigned int channel , int count , PlannedVelocityData * pMData )
```

## Documentation

```cpp
WMX3APIFUNC SetPlannedVelOverrideMultipleData ( unsigned int channel , int count , PlannedVelocityData * pMData )
```

Source: classwmx3_api_1_1_event_control.html#ad40c5b4beb36dff52ff4b33c1c4d96c2

Set multiple data points for a planned velocity override channel.

Parameters [in] channel The channel of the planned velocity override. The number of available channels is contained in the maxPveloChannel constant. [in] count The number of data points at the memory location pointed by mData. The maximum
number of data points is contained in the maxPveloData constant. [in] pMData A pointer to a memory location containing a sequence of data points. Data points are represented by PlannedVelocityData class objects.

Remarks

This function sets multiple data points for a position synchronous output channel. Any data points that have been previously set by the SetPlannedVelOverrideSingleData or SetPlannedVelOverrideMultipleData functions are cleared.

See also Planned Velocity Override
