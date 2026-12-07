# wmx3Api::Log::OpenMemoryLogBuffer

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Log
Manual version: 3.6u1

Aliases:
- wmx3Api::Log::OpenMemoryLogBuffer
- OpenMemoryLogBuffer
- WMX3APIFUNC OpenMemoryLogBuffer(unsigned int channel);
- wmx3Api::Log
- Log

## Signatures

```cpp
WMX3APIFUNC OpenMemoryLogBuffer ( unsigned int channel )
```

## Documentation

```cpp
WMX3APIFUNC OpenMemoryLogBuffer ( unsigned int channel )
```

Source: classwmx3_api_1_1_log.html#a803b4eecdd26a8de3fc039019657ea51

Open the memory log buffer.

Parameters [in] channel The channel of the memory log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxMemLogChannel constant.

Remarks

This function opens the memory log buffer. The memory log buffer must be opened before memory log operations can be performed.

The memory log buffer should be opened as early as possible if memory log operations will be used by the application, as this function can fail if the system does not have enough memory to open the log buffer.

If a function that requires the memory log buffer ( SetMemoryLog ) is called before the memory log buffer is opened, the function will attempt to open the memory log buffer automatically.

Once the memory log buffer has been opened, it does not need to be opened again unless the log buffer is closed with the CloseMemoryLogBuffer function or the engine is restarted.
