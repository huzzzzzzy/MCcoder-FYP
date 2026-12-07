# wmx3Api::EventControl::GetPlannedVelOverrideData

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::GetPlannedVelOverrideData
- GetPlannedVelOverrideData
- WMX3APIFUNC GetPlannedVelOverrideData(unsigned int channel, int *pCount, PlannedVelocityData *pMData, int maxCount);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC GetPlannedVelOverrideData ( unsigned int channel , int * pCount , PlannedVelocityData * pMData , int maxCount )
```

## Documentation

```cpp
WMX3APIFUNC GetPlannedVelOverrideData ( unsigned int channel , int * pCount , PlannedVelocityData * pMData , int maxCount )
```

Source: classwmx3_api_1_1_event_control.html#a2cbdb1cc9f4357feb0914a31521b1e06

Get all data points that are currently set for a planned velocity override channel.

Parameters [in] channel The channel of the planned velocity override. The number of available channels is contained in the maxPveloChannel constant. [out] pCount A pointer to an int that will contain the number of data points at the memory
location pointed by mData. The maximum number of data points is contained in the maxPveloData constant. [out] pMData A pointer to a memory location that will contain the sequence of data points that are currently set for the planned
velocity override channel. Enough space to store the maximum number of data points ( maxPveloData ) must be reserved. Data points are represented PlannedVelocityData class objects. [in] maxCount The maximum count of data to copy into
pMData.
