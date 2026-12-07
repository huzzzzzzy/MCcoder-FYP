# wmx3Api::Log::GetMemoryLogData

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Log
Manual version: 3.6u1

Aliases:
- wmx3Api::Log::GetMemoryLogData
- GetMemoryLogData
- wmx3Api::Log
- Log
- WMX3APIFUNC GetMemoryLogData(unsigned int channel, MemoryLogData *pData);

## Signatures

```cpp
WMX3APIFUNC GetMemoryLogData ( unsigned int channel , LogOutput * pOutput )
```

```cpp
WMX3APIFUNC GetMemoryLogData ( unsigned int channel , LogOutput ** ppOutput , unsigned int size )
```

```cpp
WMX3APIFUNC GetMemoryLogData ( unsigned int channel , MemoryLogData * pData )
```

## Overload 1

```cpp
WMX3APIFUNC GetMemoryLogData ( unsigned int channel , LogOutput * pOutput )
```

Source: classwmx3_api_1_1_log.html#a107fdf353607c36c4d59cbc3868df1f3

Retrieve data from memory log of a single module.

Parameters [in] channel The channel of the memory log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxMemLogChannel constant. [out]
pOutput A pointer to an object of a class that inherits the LogOutput class object that will contain the logged data.

Remarks

This function retrieves a maximum of maxLogOutputDataSize cycles of log data from memory log buffer each time it is called.

Only the data of the module specified in pOutput is retrieved. If SetMemoryLog is called multiple times to set multiple modules to the memory log, this function will discard the log data of the same cycle for modules other than the one
specified in the argument pOutput. To retrieve log data of multiple modules at the same time, use the GetMemoryLogData function.

The memory log buffer stores up to maxMemLogBufferSize cycles of data at one time. If the logged data is not read using GetMemoryLogData fast enough, log data will be overwritten starting from the oldest data (this can be observed by
checking for skipped cycles in the cycleCounter or the overflowFlag value of the log data.

Calling this function and retrieving data from the buffer will clear the overflowFlag until the buffer overflows again.

## Overload 2

```cpp
WMX3APIFUNC GetMemoryLogData ( unsigned int channel , LogOutput ** ppOutput , unsigned int size )
```

Source: classwmx3_api_1_1_log.html#ac595f20c45dcf42bf53c96529f2cd403

Retrieve data from memory log of multiple modules.

Parameters [in] channel The channel of the memory log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxMemLogChannel constant. [out]
ppOutput An array of pointers to objects of a class that inherits the LogOutput class object that will contain the logged data. [in] size The number of elements in the ppOutput array.

Remarks

This function retrieves a maximum of maxLogOutputDataSize cycles of log data from memory log buffer each time it is called.

Datas of the all module specified in ppOutput are retrieved. If SetMemoryLog is called multiple times to set multiple modules to the memory log, this function will discard the log data of the same cycle for modules other than the one
specified in the argument ppOutput.

The log data of multiple modules retrieved at the same time will be the data logged in the same cycle.

The memory log buffer stores up to maxMemLogBufferSize cycles of data at one time. If the logged data is not read using GetMemoryLogData fast enough, log data will be overwritten starting from the oldest data (this can be observed by
checking for skipped cycles in the cycleCounter or the overflowFlag value of the log data.

Calling this function and retrieving data from the buffer will clear the overflowFlag until the buffer overflows again.

## Overload 3

```cpp
WMX3APIFUNC GetMemoryLogData ( unsigned int channel , MemoryLogData * pData )
```

Source: classwmx3_api_1_1_log.html#ab481a5f61924fa8137db5729ddb57969

Retrieve data from memory log. This function is deprecated and is replaced by the GetMemoryLogData function. This function will be removed in a future version.

Parameters [in] channel The channel of the memory log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxMemLogChannel constant. [out] pData
A pointer to a MemoryLogData class object that will contain the logged data.

Remarks

This function retrieves a maximum of maxMemLogDataSize cycles of log data each time it is called.

The memory log buffer stores up to maxMemLogBufferSize cycles of data at one time. If the logged data is not read using GetMemoryLogData fast enough, log data will be overwritten starting from the oldest data (this can be observed by
checking for skipped cycles in the cycleCounter or the overflowFlag value of the log data.

Calling this function and retrieving data from the buffer will clear the overflowFlag until the buffer overflows again.
