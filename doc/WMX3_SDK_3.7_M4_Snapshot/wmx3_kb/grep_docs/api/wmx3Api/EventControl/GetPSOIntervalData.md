# wmx3Api::EventControl::GetPSOIntervalData

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::GetPSOIntervalData
- GetPSOIntervalData
- WMX3APIFUNC GetPSOIntervalData(unsigned int channel, double *pRangeStart, double *pRangeEnd, double *pInterval);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC GetPSOIntervalData ( unsigned int channel , double * pRangeStart , double * pRangeEnd , double * pInterval )
```

## Documentation

```cpp
WMX3APIFUNC GetPSOIntervalData ( unsigned int channel , double * pRangeStart , double * pRangeEnd , double * pInterval )
```

Source: classwmx3_api_1_1_event_control.html#a7dbee24e3746e5458cd280cd2163fb3c

Get the range and interval of a position synchronous output channel.

Parameters [in] channel The channel of the position synchronous output. The number of available channels is contained in the maxPsoChannel constant. [out] pRangeStart A pointer to a double that will contain the starting position of the
range. [out] pRangeEnd A pointer to a double that will contain the end position of the range. [out] pInterval A pointer to a double that will contain the interval between each data point.

Remarks

This function obtains the range and interval that have been set for a position synchronous output channel using the SetPSOIntervalData function.

The GetFunctionDoesNotMatchSetFunction error is returned if the data for the position synchronous output channel has been set by the SetPSOSingleData or SetPSOMultipleData functions.

## SDK 3.7 项目用法

- [pso](../../../guide/sdk37-compat/pso.md)
