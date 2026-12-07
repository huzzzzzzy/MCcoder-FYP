# wmx3Api::Log::GetMemoryLogStatus

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Log
Manual version: 3.6u1

Aliases:
- wmx3Api::Log::GetMemoryLogStatus
- GetMemoryLogStatus
- WMX3APIFUNC GetMemoryLogStatus(unsigned int channel, MemoryLogStatus *pStatus);
- wmx3Api::Log
- Log

## Signatures

```cpp
WMX3APIFUNC GetMemoryLogStatus ( unsigned int channel , MemoryLogStatus * pStatus )
```

## Documentation

```cpp
WMX3APIFUNC GetMemoryLogStatus ( unsigned int channel , MemoryLogStatus * pStatus )
```

Source: classwmx3_api_1_1_log.html#a2fb676c0f7672478fd19fcd9fc6e6730

Get the current status of the memory log operation.

Parameters [in] channel The channel of the memory log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxMemLogChannel constant. [out]
pStatus A pointer to a MemoryLogStatus that will contain the current status of the logging operation.

Remarks

This function obtains the status of the memory log.
