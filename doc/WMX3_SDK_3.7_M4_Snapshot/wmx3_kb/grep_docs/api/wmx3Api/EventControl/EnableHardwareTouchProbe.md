# wmx3Api::EventControl::EnableHardwareTouchProbe

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::EnableHardwareTouchProbe
- EnableHardwareTouchProbe
- WMX3APIFUNC EnableHardwareTouchProbe(int axis, unsigned char enable);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC EnableHardwareTouchProbe ( int axis , unsigned char enable )
```

## Documentation

```cpp
WMX3APIFUNC EnableHardwareTouchProbe ( int axis , unsigned char enable )
```

Source: classwmx3_api_1_1_event_control.html#aa33ad4fc5d279d12911bdb22c013d1e7

Enable or disable the hardware touch probe of an axis.

Parameters [in] axis The axis of the hardware touch probe. [in] enable Set to 0 to disable the hardware touch probe and 1 to enable the hardware touch probe.
