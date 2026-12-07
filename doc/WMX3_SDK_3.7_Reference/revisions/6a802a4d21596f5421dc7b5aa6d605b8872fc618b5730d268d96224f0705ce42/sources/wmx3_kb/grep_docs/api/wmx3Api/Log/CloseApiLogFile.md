# wmx3Api::Log::CloseApiLogFile

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::Log

Aliases:
- wmx3Api::Log::CloseApiLogFile
- CloseApiLogFile
- WMX3APIFUNC CloseApiLogFile(FILE* pFile);
- wmx3Api::Log
- Log

## Signatures

```cpp
WMX3APIFUNC CloseApiLogFile ( FILE * pFile )
```

## Documentation

```cpp
WMX3APIFUNC CloseApiLogFile ( FILE * pFile )
```

Source: classwmx3_api_1_1_log.html#a2e0d4155baf7de63644c03a5943e1a5a

Close an API log file.

Parameters [in] pFile A pointer to a FILE object that represents the opened API log file.

Remarks

This function closes an API log file that has been opened with the OpenApiLogFile function.
