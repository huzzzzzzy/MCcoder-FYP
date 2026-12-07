# wmx3Api::EventControl::GetSoftwareTouchProbeCounterValue

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::GetSoftwareTouchProbeCounterValue
- GetSoftwareTouchProbeCounterValue
- WMX3APIFUNC GetSoftwareTouchProbeCounterValue(unsigned int channel, unsigned char *pLatched, double *pCounterValue);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC GetSoftwareTouchProbeCounterValue ( unsigned int channel , unsigned char * pLatched , double * pCounterValue )
```

## Documentation

```cpp
WMX3APIFUNC GetSoftwareTouchProbeCounterValue ( unsigned int channel , unsigned char * pLatched , double * pCounterValue )
```

Source: classwmx3_api_1_1_event_control.html#ad02bd9a20dec8c0ff364006d238f218a

Get latched data of software touch probe.

Parameters [in] channel The channel of the software touch probe. [out] pLatched A pointer to an unsigned char that will contain whether the software touch probe channel has latched data. This value is set to 1 if encoder data has been
latched. This value is reset to 0 whenever the GetSoftwareTouchProbeCounterValue API function is called. [out] pCounterValue The encoder data latched by the software touch probe.
