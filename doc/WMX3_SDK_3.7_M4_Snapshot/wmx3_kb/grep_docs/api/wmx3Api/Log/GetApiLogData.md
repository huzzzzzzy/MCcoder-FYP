# wmx3Api::Log::GetApiLogData

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Log
Manual version: 3.6u1

Aliases:
- wmx3Api::Log::GetApiLogData
- GetApiLogData
- WMX3APIFUNC GetApiLogData(FILE* pFile, unsigned char* pDataBuff, unsigned int buffSize);
- WMX3APIFUNC GetApiLogData(FILE* pFile, unsigned char* pDataBuff, unsigned int buffSize, ApiLogInfo* pApiLogInfo = NULL);
- wmx3Api::Log
- Log

## Signatures

```cpp
WMX3APIFUNC GetApiLogData ( FILE * pFile , unsigned char * pDataBuff , unsigned int buffSize , ApiLogInfo * pApiLogInfo = NULL )
```

## Documentation

```cpp
WMX3APIFUNC GetApiLogData ( FILE * pFile , unsigned char * pDataBuff , unsigned int buffSize , ApiLogInfo * pApiLogInfo = NULL )
```

Source: classwmx3_api_1_1_log.html#aa68bf2aa8afdc758312bccb0a7abce67

Extract the information of one API function call from the API log file.

Parameters [in] pFile A pointer to a FILE object that represents the opened API log file. [in] pDataBuff A pointer to a char buffer that contains the extracted raw data. [in] buffSize The size of the buffer pointed by pDataBuff in units of
bytes. [out] pApiLogInfo An optional argument that is a pointer to an ApiLogInfo class object that returns additional information regarding the API function call data.

Remarks

This function extracts the information of one API function call from the API log file opened with the OpenApiLogFile function. The raw data can be converted to a string message with the ApiLogToString function that is defined in the module
that defines the called API function .

For additional information, see the link under "See also" below.

See also Extracting the API Log Information
