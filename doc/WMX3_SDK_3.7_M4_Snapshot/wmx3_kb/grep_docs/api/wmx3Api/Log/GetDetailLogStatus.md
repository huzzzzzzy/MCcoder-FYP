# wmx3Api::Log::GetDetailLogStatus

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Log
Manual version: 3.6u1

Aliases:
- wmx3Api::Log::GetDetailLogStatus
- GetDetailLogStatus
- WMX3APIFUNC GetDetailLogStatus(unsigned int channel, DetailLogStatus *pStatus);
- wmx3Api::Log
- Log

## Signatures

```cpp
WMX3APIFUNC GetDetailLogStatus ( unsigned int channel , DetailLogStatus * pStatus )
```

## Documentation

```cpp
WMX3APIFUNC GetDetailLogStatus ( unsigned int channel , DetailLogStatus * pStatus )
```

Source: classwmx3_api_1_1_log.html#a964c5393dfec0b8ff7f98aed02d1ef1a

Get the current status of the data logging operation. Compared to GetLogStatus , more detailed statuses can be obtained.

Parameters [in] channel The channel of the log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxLogChannel constant. [out] pStatus A
pointer to a DetailLogStatus that will contain the current status of the logging operation.

Remarks

This function obtains the detailed status of the current logging operation.
