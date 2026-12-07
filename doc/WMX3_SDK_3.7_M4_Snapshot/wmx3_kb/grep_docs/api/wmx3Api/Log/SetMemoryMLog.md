# wmx3Api::Log::SetMemoryMLog

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Log
Manual version: 3.6u1

Aliases:
- wmx3Api::Log::SetMemoryMLog
- SetMemoryMLog
- WMX3APIFUNC SetMemoryMLog(unsigned int channel, MAddress *pMAddress, unsigned int size);
- wmx3Api::Log
- Log

## Signatures

```cpp
WMX3APIFUNC SetMemoryMLog ( unsigned int channel , MAddress * pMAddress , unsigned int size )
```

## Documentation

```cpp
WMX3APIFUNC SetMemoryMLog ( unsigned int channel , MAddress * pMAddress , unsigned int size )
```

Source: classwmx3_api_1_1_log.html#a500b3b5fa35ca0d3b15e3ea198d4b3bb

Set user memory memory log settings. This function is deprecated and is replaced by the SetMemoryLog function. This function will be removed in a future version.

Parameters [in] channel The channel of the memory log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxMemLogChannel constant. [in]
pMAddress An array of user memory addresses. Multiple contiguous bits can be specified by setting size to the number of bits. [in] size The number elements in the pMAddress array.

Remarks

This function should be called before calling StartMemoryLog to specify regions of the user memory to log with the memory log function.

The total amount of user memory that will be logged cannot be greater than maxMemLogMDataByteSize . Bytes count against this limit even if only one bit of the byte is actually logged.

The memory log buffer stores up to maxMemLogBufferSize cycles of data at one time. If the logged data is not read using GetMemoryLogData fast enough, log data will be overwritten starting from the oldest data (this can be observed by
checking for skipped cycles in the cycleCounter or the overflowFlag value of the log data.
