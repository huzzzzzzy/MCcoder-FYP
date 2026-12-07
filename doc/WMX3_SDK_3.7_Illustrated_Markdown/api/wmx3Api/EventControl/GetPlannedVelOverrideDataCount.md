# wmx3Api::EventControl::GetPlannedVelOverrideDataCount

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::EventControl

Aliases:
- wmx3Api::EventControl::GetPlannedVelOverrideDataCount
- GetPlannedVelOverrideDataCount
- WMX3APIFUNC GetPlannedVelOverrideDataCount(unsigned int channel, int *pCount);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC GetPlannedVelOverrideDataCount ( unsigned int channel , int * pCount )
```

## Documentation

```cpp
WMX3APIFUNC GetPlannedVelOverrideDataCount ( unsigned int channel , int * pCount )
```

Source: classwmx3_api_1_1_event_control.html#a914e0dceb310afae791a9f9f21b37b59

Get the number of data points that are currently set for a planned velocity override channel.

Parameters [in] channel The channel of the planned velocity override. The number of available channels is contained in the maxPveloChannel constant. [out] pCount A pointer to an int that will contain the number of data points that are set
for the planned velocity override channel. The maximum number of data points is contained in the constants::maxPveloData .
