# wmx3Api::Log::StopMemoryLog

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Log
Manual version: 3.6u1

Aliases:
- wmx3Api::Log::StopMemoryLog
- StopMemoryLog
- WMX3APIFUNC StopMemoryLog(unsigned int channel);
- wmx3Api::Log
- Log

## Signatures

```cpp
WMX3APIFUNC StopMemoryLog ( unsigned int channel )
```

## Documentation

```cpp
WMX3APIFUNC StopMemoryLog ( unsigned int channel )
```

Source: classwmx3_api_1_1_log.html#a3f59371a7a413c4b498afa5af85d2fe3

Stop the memory log operation.

Parameters [in] channel The channel of the memory log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxMemLogChannel constant.

Remarks

When this function is called, the engine will stop recording data to the memory log.
