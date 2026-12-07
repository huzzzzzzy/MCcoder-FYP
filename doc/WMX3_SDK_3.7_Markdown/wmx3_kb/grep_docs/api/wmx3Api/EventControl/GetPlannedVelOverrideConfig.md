# wmx3Api::EventControl::GetPlannedVelOverrideConfig

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::EventControl

Aliases:
- wmx3Api::EventControl::GetPlannedVelOverrideConfig
- GetPlannedVelOverrideConfig
- WMX3APIFUNC GetPlannedVelOverrideConfig(unsigned int channel, ComparisonType::T *pType, ComparatorSource *pSource, int *pAxis);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC GetPlannedVelOverrideConfig ( unsigned int channel , ComparisonType::T * pType , ComparatorSource * pSource , int * pAxis )
```

## Documentation

```cpp
WMX3APIFUNC GetPlannedVelOverrideConfig ( unsigned int channel , ComparisonType::T * pType , ComparatorSource * pSource , int * pAxis )
```

Source: classwmx3_api_1_1_event_control.html#af03df996486e3861c2747b2754cdb182

Get parameters for a planned velocity override channel.

Parameters [in] channel The channel of the planned velocity override. The number of available channels is contained in the maxPveloChannel constant. [out] pType A pointer to a ComparisonType that will contain the type of comparison to
perform. [out] pSource A pointer to a ComparatorSource class object that specifies the source to use for the comparison. [out] pAxis A pointer to an int that will contain the axis to override the velocity of when the condition yields true.
