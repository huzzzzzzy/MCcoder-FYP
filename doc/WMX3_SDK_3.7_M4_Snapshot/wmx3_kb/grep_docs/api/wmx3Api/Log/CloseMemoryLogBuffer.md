# wmx3Api::Log::CloseMemoryLogBuffer

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Log
Manual version: 3.6u1

Aliases:
- wmx3Api::Log::CloseMemoryLogBuffer
- CloseMemoryLogBuffer
- WMX3APIFUNC CloseMemoryLogBuffer(unsigned int channel);
- wmx3Api::Log
- Log

## Signatures

```cpp
WMX3APIFUNC CloseMemoryLogBuffer ( unsigned int channel )
```

## Documentation

```cpp
WMX3APIFUNC CloseMemoryLogBuffer ( unsigned int channel )
```

Source: classwmx3_api_1_1_log.html#acc7136b4dac724b562f12058800f6623

Close the memory log buffer.

Parameters [in] channel The channel of the memory log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxMemLogChannel constant.

Remarks

This function closes the memory log buffer that has been opened by the OpenMemoryLogBuffer function. This frees the memory that has been used for the memory log buffer. Once the memory log buffer is closed, memory log functions will be
unavailable until the memory log buffer is reopened using the OpenMemoryLogBuffer function.

It is not neccessary to close the memory log buffer once it is opened. For most cases, the memory log buffer should be opened during initialization and kept open for the entire session.

It is not necessary to call this function before closing the WMX3 engine. All buffers that were open at the time that the WMX3 engine closes will be closed automatically.
