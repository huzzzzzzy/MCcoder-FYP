# wmx3Api::EventControl::GetPSODataCount

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::GetPSODataCount
- GetPSODataCount
- WMX3APIFUNC GetPSODataCount(unsigned int channel, int *pCount);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC GetPSODataCount ( unsigned int channel , int * pCount )
```

## Documentation

```cpp
WMX3APIFUNC GetPSODataCount ( unsigned int channel , int * pCount )
```

Source: classwmx3_api_1_1_event_control.html#a7f79602cf173ea46e8e2ec8544afc5c1

Get the number of data points that are currently set for a position synchronous output channel.

Parameters [in] channel The channel of the position synchronous output. The number of available channels is contained in the maxPsoChannel constant. [out] pCount A pointer to an int that will contain the number of data points that are set
for the position synchronous output channel. The maximum number of data points is contained in the maxPsoData constant.

Remarks

This function obtains the number of data points that have been set for a position synchronous output channel using the SetPSOSingleData or SetPSOMultipleData functions.

The GetFunctionDoesNotMatchSetFunction error is returned if the data for the position synchronous output channel has been set by the SetPSOIntervalData function.

## SDK 3.7 项目用法

- [pso](../../../guide/sdk37-compat/pso.md)
