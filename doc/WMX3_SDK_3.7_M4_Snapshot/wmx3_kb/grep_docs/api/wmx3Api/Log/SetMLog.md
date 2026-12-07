# wmx3Api::Log::SetMLog

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Log
Manual version: 3.6u1

Aliases:
- wmx3Api::Log::SetMLog
- SetMLog
- WMX3APIFUNC SetMLog(unsigned int channel, MAddress *pMAddress, unsigned int size);
- wmx3Api::Log
- Log

## Signatures

```cpp
WMX3APIFUNC SetMLog ( unsigned int channel , MAddress * pMAddress , unsigned int size )
```

## Documentation

```cpp
WMX3APIFUNC SetMLog ( unsigned int channel , MAddress * pMAddress , unsigned int size )
```

Source: classwmx3_api_1_1_log.html#a6615d558460e3f6a0944a06b1a194616

Set data logging settings for logging user memory data. This function is deprecated and is replaced by the SetLog function. This function will be removed in a future version.

Parameters [in] channel The channel of the log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxLogChannel constant. [in] pMAddress An
array of user memory addresses. The size parameter must be specified. Multiple contiguous bits can be specified by setting size to the number of bits. [in] size The number elements in the pMAddress array.

Remarks

This function can be called to specify the data log function to log user memory data when StartLog is called. User memory data can be logged alongside position/velocity data by calling both SetLog and SetMLog .
