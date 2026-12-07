# wmx3Api::Log::OpenApiLogFile

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Log
Manual version: 3.6u1

Aliases:
- wmx3Api::Log::OpenApiLogFile
- OpenApiLogFile
- wmx3Api::Log
- WMX3APIFUNC OpenApiLogFile(char *pPath, FILE **ppFile);
- Log
- WMX3APIFUNC OpenApiLogFile(wchar_t *pPath, FILE **ppFile);

## Signatures

```cpp
WMX3APIFUNC OpenApiLogFile ( char * pPath , FILE ** ppFile )
```

```cpp
WMX3APIFUNC OpenApiLogFile ( wchar_t * pPath , FILE ** ppFile )
```

## Overload 1

```cpp
WMX3APIFUNC OpenApiLogFile ( char * pPath , FILE ** ppFile )
```

Source: classwmx3_api_1_1_log.html#aa80aebf5de7a10d9eb265b77f8fef9e0

Open an API log file to extract information from the contents.

Parameters [in] pPath The absolute or relative file path of the API log file to open. [out] ppFile A pointer to a FILE pointer that will return a pointer to a FILE object representing the opened file.

Remarks

This function opens an API log file that is created with the StartApiLog function. The StopApiLog function must first be called to close the file.

See also Extracting the API Log Information

## Overload 2

```cpp
WMX3APIFUNC OpenApiLogFile ( wchar_t * pPath , FILE ** ppFile )
```

Source: classwmx3_api_1_1_log.html#a94206c8ea45772d3fb1519cb178e5608

Open an API log file to extract information from the contents.

Parameters [in] pPath The absolute or relative file path of the API log file to open. [out] ppFile A pointer to a FILE pointer that will return a pointer to a FILE object representing the opened file.

Remarks

This function is a variation of OpenApiLogFile that accepts a wchar_t array for the file path string. Use this function when using Unicode character sets.
