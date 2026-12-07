# wmx3Api::EventControl::IsSoftwareTouchProbeLatched

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::IsSoftwareTouchProbeLatched
- IsSoftwareTouchProbeLatched
- WMX3APIFUNC IsSoftwareTouchProbeLatched(unsigned int channel, unsigned char *pLatched);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC IsSoftwareTouchProbeLatched ( unsigned int channel , unsigned char * pLatched )
```

## Documentation

```cpp
WMX3APIFUNC IsSoftwareTouchProbeLatched ( unsigned int channel , unsigned char * pLatched )
```

Source: classwmx3_api_1_1_event_control.html#ae6e1e691615961d98f4562b3f0e4f5a4

Check whether a software touch probe channel has latched data.

Parameters [in] channel The channel of the software touch probe. [out] pLatched A pointer to an unsigned char that will contain whether the software touch probe channel has latched data. This value is set to 1 if encoder data has been
latched. This value is reset to 0 whenever the GetSoftwareTouchProbeCounterValue API function is called.
