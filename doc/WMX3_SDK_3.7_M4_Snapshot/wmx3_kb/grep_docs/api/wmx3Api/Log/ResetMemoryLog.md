# wmx3Api::Log::ResetMemoryLog

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Log
Manual version: 3.6u1

Aliases:
- wmx3Api::Log::ResetMemoryLog
- ResetMemoryLog
- wmx3Api::Log
- Log

## Signatures

```cpp
WMX3APIFUNC ResetMemoryLog ( unsigned int channel )
```

## Documentation

```cpp
WMX3APIFUNC ResetMemoryLog ( unsigned int channel )
```

Source: classwmx3_api_1_1_log.html#a0872992469b4c49fda93e044af017897

Reset the memory log settings, options, and statuses for the specified memory log channel.

Parameters [in] channel The channel of the memory log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxMemLogChannel constant.

Remarks

When this function is called, all memory log settings, options, and statuses are cleared for the specified channel.

This function cannot be called while a memory log operation is active. The logState of the memory log channel obtained with the GetMemoryLogStatus function must be Idle .
