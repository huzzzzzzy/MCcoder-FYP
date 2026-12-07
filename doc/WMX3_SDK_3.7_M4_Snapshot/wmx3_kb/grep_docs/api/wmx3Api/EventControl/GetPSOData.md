# wmx3Api::EventControl::GetPSOData

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::GetPSOData
- GetPSOData
- WMX3APIFUNC GetPSOData(unsigned int channel, int *pCount, double *pMData, int maxCount);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC GetPSOData ( unsigned int channel , int * pCount , double * pMData , int maxCount )
```

## Documentation

```cpp
WMX3APIFUNC GetPSOData ( unsigned int channel , int * pCount , double * pMData , int maxCount )
```

Source: classwmx3_api_1_1_event_control.html#a3bcec59b46e8ae5eed9c27048b852f68

Get all data points that are currently set for a position synchronous output channel.

Parameters [in] channel The channel of the position synchronous output. The number of available channels is contained in the maxPsoChannel constant. [out] pCount A pointer to an int that will contain the number of data points at the memory
location pointed by mData. The maximum number of data points is contained in the maxPsoData constant. [out] pMData A pointer to a memory location that will contain the sequence of data points that are currently set for the position
synchronous output channel. Enough space for the maximum number of data points ( maxPsoData ) must be reserved. [in] maxCount The maximum count of data to copy into pMData.

Remarks

This function obtains the data points that have been set for a position synchronous output channel using the SetPSOSingleData or SetPSOMultipleData functions.

The GetFunctionDoesNotMatchSetFunction error is returned if the data for the position synchronous output channel has been set by the SetPSOIntervalData function.

## SDK 3.7 项目用法

- [pso](../../../guide/sdk37-compat/pso.md)
