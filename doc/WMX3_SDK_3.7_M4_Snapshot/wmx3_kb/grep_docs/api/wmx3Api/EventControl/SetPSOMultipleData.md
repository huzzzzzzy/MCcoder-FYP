# wmx3Api::EventControl::SetPSOMultipleData

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::SetPSOMultipleData
- SetPSOMultipleData
- WMX3APIFUNC SetPSOMultipleData(unsigned int channel, int count, double *pMData);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC SetPSOMultipleData ( unsigned int channel , int count , double * pMData )
```

## Documentation

```cpp
WMX3APIFUNC SetPSOMultipleData ( unsigned int channel , int count , double * pMData )
```

Source: classwmx3_api_1_1_event_control.html#a83321d6e7e5fa093778991f604dbfbba

Set multiple data points for a position synchronous output channel.

Parameters [in] channel The channel of the position synchronous output. The number of available channels is contained in the maxPsoChannel constant. [in] count The number of data points at the memory location pointed by mData. The maximum
number of data points is contained in the maxPsoData constant. [in] pMData A pointer to memory location containing a sequence of data points.

Remarks

This function sets multiple data points for a position synchronous output channel. Any data points that have been previously set by the SetPSOSingleData , SetPSOMultipleData , or SetPSOIntervalData functions are cleared.

See also Position Synchronous Output (PSO)

## SDK 3.7 项目用法

- [pso](../../../guide/sdk37-compat/pso.md)
