# wmx3Api::Log::SetMemoryLogOption

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Log
Manual version: 3.6u1

Aliases:
- wmx3Api::Log::SetMemoryLogOption
- SetMemoryLogOption
- wmx3Api::Log
- Log

## Signatures

```cpp
WMX3APIFUNC SetMemoryLogOption ( unsigned int channel , MemoryLogOptions * pOption )
```

## Documentation

```cpp
WMX3APIFUNC SetMemoryLogOption ( unsigned int channel , MemoryLogOptions * pOption )
```

Source: classwmx3_api_1_1_log.html#a39214500b04b43547691b41d6c922d02

Set the memory log options for a memory log channel.

Parameters [in] channel The channel of the memory log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxMemLogChannel constant. [in] pOption
A pointer to an object of the MemoryLogOptions class that contains the memory log options.

Remarks

This function sets the memory log options for a log channel. These options are applied each time a memory log operation is started by the specified channel.

Before this function is called for a memory log channel, the default memory log options are applied (these default memory log options can be obtained by calling GetMemoryLogOption before calling this function).
