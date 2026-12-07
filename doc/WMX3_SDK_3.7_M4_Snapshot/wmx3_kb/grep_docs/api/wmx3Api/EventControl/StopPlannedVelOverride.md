# wmx3Api::EventControl::StopPlannedVelOverride

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::StopPlannedVelOverride
- StopPlannedVelOverride
- WMX3APIFUNC StopPlannedVelOverride(unsigned int channel);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC StopPlannedVelOverride ( unsigned int channel )
```

## Documentation

```cpp
WMX3APIFUNC StopPlannedVelOverride ( unsigned int channel )
```

Source: classwmx3_api_1_1_event_control.html#ae58a0a689aae1c5648a61cf9fa9df29a

Stop a planned velocity override channel. A stopped planned velocity override channel will stop controlling any outputs.

Parameters [in] channel The channel of the planned velocity override. The number of available channels is contained in the maxPveloChannel constant.
