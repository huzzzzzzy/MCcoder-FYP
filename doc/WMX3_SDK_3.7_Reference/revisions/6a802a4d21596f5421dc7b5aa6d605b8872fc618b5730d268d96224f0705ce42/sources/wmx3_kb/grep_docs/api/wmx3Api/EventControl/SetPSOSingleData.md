# wmx3Api::EventControl::SetPSOSingleData

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment
Reference scope: project SDK 3.7


Kind: method family
Owner: wmx3Api::EventControl

Aliases:
- wmx3Api::EventControl::SetPSOSingleData
- SetPSOSingleData
- WMX3APIFUNC SetPSOSingleData(unsigned int channel, double sData);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC SetPSOSingleData ( unsigned int channel , double sData )
```

## Documentation

```cpp
WMX3APIFUNC SetPSOSingleData ( unsigned int channel , double sData )
```

Source: classwmx3_api_1_1_event_control.html#a76fe1c74c78695c0547f5bdb3b317a50

Set a single data point for a position synchronous output channel.

Parameters [in] channel The channel of the position synchronous output. The number of available channels is contained in the maxPsoChannel constant. [in] sData The data point.

Remarks

This function sets a single data point for a position synchronous output channel. Any data points that have been previously set by the SetPSOSingleData , SetPSOMultipleData , or SetPSOIntervalData functions are cleared.

See also Position Synchronous Output (PSO)

## SDK 3.7 项目用法

- [pso](../../../guide/sdk37-compat/pso.md)
