# wmx3Api::Log::StartMemoryLog

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Log
Manual version: 3.6u1

Aliases:
- wmx3Api::Log::StartMemoryLog
- StartMemoryLog
- WMX3APIFUNC StartMemoryLog(unsigned int channel);
- wmx3Api::Log
- Log

## Signatures

```cpp
WMX3APIFUNC StartMemoryLog ( unsigned int channel )
```

## Documentation

```cpp
WMX3APIFUNC StartMemoryLog ( unsigned int channel )
```

Source: classwmx3_api_1_1_log.html#aeb6a19318e65c8b80e6cbaba0c82c091

Start the memory log operation.

Parameters [in] channel The channel of the memory log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxMemLogChannel constant.

Remarks

Memory log settings must first be set using the SetMemoryLog API function.

When this function is called, the data specified by functions such as SetMemoryLog will be recorded to a preallocated buffer every cycle. The recording continues until the StopMemoryLog function is called or an error is encountered.

Call the GetMemoryLogStatus API function to obtain the status of the logging operation.
