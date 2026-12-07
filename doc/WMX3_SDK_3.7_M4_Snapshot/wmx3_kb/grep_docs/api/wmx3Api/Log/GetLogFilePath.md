# wmx3Api::Log::GetLogFilePath

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Log
Manual version: 3.6u1

Aliases:
- wmx3Api::Log::GetLogFilePath
- GetLogFilePath
- wmx3Api::Log
- WMX3APIFUNC GetLogFilePath(unsigned int channel, LogFilePathA *pPath);
- Log
- WMX3APIFUNC GetLogFilePath(unsigned int channel, LogFilePathW *pPath);

## Signatures

```cpp
WMX3APIFUNC GetLogFilePath ( unsigned int channel , LogFilePathA * pPath )
```

```cpp
WMX3APIFUNC GetLogFilePath ( unsigned int channel , LogFilePathW * pPath )
```

## Overload 1

```cpp
WMX3APIFUNC GetLogFilePath ( unsigned int channel , LogFilePathA * pPath )
```

Source: classwmx3_api_1_1_log.html#af1099484cde5073c4659e38a03c24485

Get the file path for a log channel.

Parameters [in] channel The channel of the log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxLogChannel constant. [out] pPath A pointer
to an object of the LogFilePathA class that will contain the file path.

Remarks

This function gets the file path of a log channel. This is the file path that the log file will be saved to when a log operation is started by the log channel.

The file path is obtained as a char string. To obtain the file path as a wchar_t string, use the GetLogFilePath function.

## Overload 2

```cpp
WMX3APIFUNC GetLogFilePath ( unsigned int channel , LogFilePathW * pPath )
```

Source: classwmx3_api_1_1_log.html#a8189386d15c4db9efbd6f5e60e9b8e9a

Get the file path for a log channel.

Parameters [in] channel The channel of the log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxLogChannel constant. [out] pPath A pointer
to an object of the LogFilePathW class that will contain the file path.

Remarks

This function gets the file path of a log channel. This is the file path that the log file will be saved to when a log operation is started by the log channel.

The file path is obtained as a wchar_t string. To obtain the file path as a char string, use the GetLogFilePath function.
