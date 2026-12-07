# wmx3Api::EventControl::EnableSoftwareTouchProbe

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::EnableSoftwareTouchProbe
- EnableSoftwareTouchProbe
- WMX3APIFUNC EnableSoftwareTouchProbe(unsigned int channel, unsigned char enable);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC EnableSoftwareTouchProbe ( unsigned int channel , unsigned char enable )
```

## Documentation

```cpp
WMX3APIFUNC EnableSoftwareTouchProbe ( unsigned int channel , unsigned char enable )
```

Source: classwmx3_api_1_1_event_control.html#a94cb29559a82ab98d7236083e493b736

Enable a software touch probe channel. A software touch probe channel will only latch encoder data when enabled.

Parameters [in] channel The channel of the software touch probe. [in] enable Set to 0 to disable the software touch probe and 1 to enable the software touch probe.
