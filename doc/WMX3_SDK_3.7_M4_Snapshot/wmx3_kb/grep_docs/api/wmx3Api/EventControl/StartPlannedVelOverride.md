# wmx3Api::EventControl::StartPlannedVelOverride

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::StartPlannedVelOverride
- StartPlannedVelOverride
- WMX3APIFUNC StartPlannedVelOverride(unsigned int channel);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC StartPlannedVelOverride ( unsigned int channel )
```

## Documentation

```cpp
WMX3APIFUNC StartPlannedVelOverride ( unsigned int channel )
```

Source: classwmx3_api_1_1_event_control.html#aeeea5c87818db2b095d28eeffde72072

Start a planned velocity override channel. A planned velocity override channel must be started before it controls the output.

Parameters [in] channel The channel of the planned velocity override. The number of available channels is contained in the maxPveloChannel constant.

See also Planned Velocity Override
