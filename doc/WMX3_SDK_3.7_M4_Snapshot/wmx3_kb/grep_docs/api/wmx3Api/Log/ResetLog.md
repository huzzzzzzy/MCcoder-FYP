# wmx3Api::Log::ResetLog

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Log
Manual version: 3.6u1

Aliases:
- wmx3Api::Log::ResetLog
- ResetLog
- WMX3APIFUNC ResetLog(unsigned int channel);
- wmx3Api::Log
- Log

## Signatures

```cpp
WMX3APIFUNC ResetLog ( unsigned int channel )
```

## Documentation

```cpp
WMX3APIFUNC ResetLog ( unsigned int channel )
```

Source: classwmx3_api_1_1_log.html#ab7506879753783b98e88562b6e89de30

Reset the log settings, options, and statuses for the specified log channel.

Parameters [in] channel The channel of the log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxLogChannel constant.

Remarks

When this function is called, all log settings, options, and statuses are cleared for the specified channel.

This function cannot be called while a logging operation is active. The state of the log channel obtained with the GetDetailLogStatus function must be Finished , WriteFail , or BufferOverflow .
