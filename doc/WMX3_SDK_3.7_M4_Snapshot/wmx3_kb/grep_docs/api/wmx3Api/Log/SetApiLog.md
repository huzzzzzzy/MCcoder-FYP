# wmx3Api::Log::SetApiLog

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Log
Manual version: 3.6u1

Aliases:
- wmx3Api::Log::SetApiLog
- SetApiLog
- wmx3Api::Log
- WMX3APIFUNC SetApiLog(char *pPath, ApiLogOptions *pOptions = NULL, unsigned int buffSize = 16777216);
- Log
- WMX3APIFUNC SetApiLog(wchar_t *pPath, ApiLogOptions *pOptions = NULL, unsigned int buffSize = 16777216);

## Signatures

```cpp
WMX3APIFUNC SetApiLog ( char * pPath , ApiLogOptions * pOptions = NULL , unsigned int buffSize = 16777216 )
```

```cpp
WMX3APIFUNC SetApiLog ( wchar_t * pPath , ApiLogOptions * pOptions = NULL , unsigned int buffSize = 16777216 )
```

## Overload 1

```cpp
WMX3APIFUNC SetApiLog ( char * pPath , ApiLogOptions * pOptions = NULL , unsigned int buffSize = 16777216 )
```

Source: classwmx3_api_1_1_log.html#a3a9ad27c1e375821bccb186ba654931d

Set the parameters for the API log.

Parameters [in] pPath The absolute file path to save the API log file to. [in] pOptions An optional argument that specifies options for the API log. [in] buffSize An optional argument that specifies the size of the buffer memory to allocate
for the API log, in units of bytes. If not specified, a buffer memory of the default size will be allocated.

Remarks

This function sets the parameters for the API log. This function must be called before calling the StartApiLog function.

The API log records API function call data to file. Information is extracted from the API log file with the GetApiLogData function. For additional information, see the link under "See also" below.

This function allocates memory each time it is called. If there is not enough contiguous memory in the real time operating system space, an error will be returned.

See also Configuring the API Log

## Overload 2

```cpp
WMX3APIFUNC SetApiLog ( wchar_t * pPath , ApiLogOptions * pOptions = NULL , unsigned int buffSize = 16777216 )
```

Source: classwmx3_api_1_1_log.html#ad68679d09017aa1543b35b54148f7f21

Set the parameters for the API log.

Parameters [in] pPath The absolute file path to save the log file to. [in] pOptions An optional argument that specifies options for the API log. [in] buffSize The size of the buffer memory to allocate for the API log, in units of bytes.

Remarks

This function is a variation of SetApiLog that accepts a wchar_t array for the file path string. Use this function when using Unicode character sets.
