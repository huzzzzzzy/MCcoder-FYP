# wmx3Api::Log::SetMemoryIOLog

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Log
Manual version: 3.6u1

Aliases:
- wmx3Api::Log::SetMemoryIOLog
- SetMemoryIOLog
- WMX3APIFUNC SetMemoryIOLog(unsigned int channel, IOAddress *pInputIOAddress, unsigned int inputSize, IOAddress *pOutputIOAddress, unsigned int outputSize);
- wmx3Api::Log
- Log

## Signatures

```cpp
WMX3APIFUNC SetMemoryIOLog ( unsigned int channel , IOAddress * pInputIOAddress , unsigned int inputSize , IOAddress * pOutputIOAddress , unsigned int outputSize )
```

## Documentation

```cpp
WMX3APIFUNC SetMemoryIOLog ( unsigned int channel , IOAddress * pInputIOAddress , unsigned int inputSize , IOAddress * pOutputIOAddress , unsigned int outputSize )
```

Source: classwmx3_api_1_1_log.html#a829661e3b8426af996185952eb5339a9

Set I/O memory log settings. This function is deprecated and is replaced by the SetMemoryLog function. This function will be removed in a future version.

Parameters [in] channel The channel of the memory log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxMemLogChannel constant. [in]
pInputIOAddress An array of I/O input addresses. Multiple contiguous bits can be specified by setting size to the number of bits. [in] inputSize The number elements in the pInputIOAddress array. [in] pOutputIOAddress An array of I/O output
addresses. Multiple contiguous bits can be specified by setting size to the number of bits. [in] outputSize The number of elements in the pOutputIOAddress array.

Remarks

This function should be called before calling StartMemoryLog to specify regions of the I/O to log with the memory log function.

The total amount of I/O that will be logged cannot be greater than maxMemLogIoInputByteSize for inputs and maxMemLogIoOutputByteSize for outputs. Bytes count against this limit even if only one bit of the byte is actually logged.

The memory log buffer stores up to maxMemLogBufferSize cycles of data at one time. If the logged data is not read using GetMemoryLogData fast enough, log data will be overwritten starting from the oldest data (this can be observed by
checking for skipped cycles in the cycleCounter or the overflowFlag value of the log data.
