# wmx3Api::Log::GetLogStatus

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Log
Manual version: 3.6u1

Aliases:
- wmx3Api::Log::GetLogStatus
- GetLogStatus
- WMX3APIFUNC GetLogStatus(unsigned int channel, LogStatus *pStatus);
- wmx3Api::Log
- Log

## Signatures

```cpp
WMX3APIFUNC GetLogStatus ( unsigned int channel , LogStatus * pStatus )
```

## Documentation

```cpp
WMX3APIFUNC GetLogStatus ( unsigned int channel , LogStatus * pStatus )
```

Source: classwmx3_api_1_1_log.html#a2291151f259e26c9b6eee47378b043c3

Get the current status of the data logging operation.

Parameters [in] channel The channel of the log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxLogChannel constant. [out] pStatus A
pointer to a LogStatus that will contain the current status of the logging operation.

Remarks

This function obtains the status of the current logging operation. This function may be called after starting a logging operation using StartLog to observe the progress of the logging operation.

The samplesToCollect , samplesCollected , and samplesWritten values contain the same information as the millisecondsToCollect , millisecondsCollected , and millisecondsWritten values. The difference between these two groups of values is the
unit.

If logging is stopped because of write failure, verify that the application calling the log function has permission to write to the specified file path of the log file.

If logging is stopped because of buffer overflow, reduce the number of axes to log data, reduce the number of types of data to log, increase the sampling period (reduce the sampling frequency), or improve the file write speed of the PC.
