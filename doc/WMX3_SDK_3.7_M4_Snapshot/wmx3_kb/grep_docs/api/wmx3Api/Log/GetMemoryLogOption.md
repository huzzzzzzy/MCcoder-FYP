# wmx3Api::Log::GetMemoryLogOption

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Log
Manual version: 3.6u1

Aliases:
- wmx3Api::Log::GetMemoryLogOption
- GetMemoryLogOption
- wmx3Api::Log
- Log

## Signatures

```cpp
WMX3APIFUNC GetMemoryLogOption ( unsigned int channel , MemoryLogOptions * pOption )
```

## Documentation

```cpp
WMX3APIFUNC GetMemoryLogOption ( unsigned int channel , MemoryLogOptions * pOption )
```

Source: classwmx3_api_1_1_log.html#a5996b4be6302b8e62bca9c6e3a8d77e6

Get the memory log options for a memory log channel.

Parameters [in] channel The channel of the memory log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxMemLogChannel constant. [out]
pOption A pointer to an object of the MemoryLogOptions class will contain the memory log options.

Remarks

This function gets the memory log options for a memory log channel.
