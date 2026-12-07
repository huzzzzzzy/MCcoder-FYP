# wmx3Api::EventControl::SetPlannedVelOverrideConfig

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::SetPlannedVelOverrideConfig
- SetPlannedVelOverrideConfig
- WMX3APIFUNC SetPlannedVelOverrideConfig(unsigned int channel, ComparisonType::T type, ComparatorSource *pSource, int axis);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC SetPlannedVelOverrideConfig ( unsigned int channel , ComparisonType::T type , ComparatorSource * pSource , int axis )
```

## Documentation

```cpp
WMX3APIFUNC SetPlannedVelOverrideConfig ( unsigned int channel , ComparisonType::T type , ComparatorSource * pSource , int axis )
```

Source: classwmx3_api_1_1_event_control.html#a138aaebcb02805a77f8233aca02b872f

Set parameters for a planned velocity override channel. A planned velocity override channel is able to override the velocity of an axis when certain conditions, such as an axis reaching a certain position, are met.

Parameters [in] channel The channel of the planned velocity override. The number of available channels is contained in the maxPveloChannel constant. [in] type The type of comparison to perform. [in] pSource A pointer to a ComparatorSource
class object that specifies the source to use for the comparison. [in] axis The axis to override the velocity of when the condition yields true.

See also Planned Velocity Override
