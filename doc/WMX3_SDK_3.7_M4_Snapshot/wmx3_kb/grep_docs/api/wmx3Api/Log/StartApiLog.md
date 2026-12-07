# wmx3Api::Log::StartApiLog

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Log
Manual version: 3.6u1

Aliases:
- wmx3Api::Log::StartApiLog
- StartApiLog
- WMX3APIFUNC StartApiLog();
- wmx3Api::Log
- Log

## Signatures

```cpp
WMX3APIFUNC StartApiLog ( )
```

## Documentation

```cpp
WMX3APIFUNC StartApiLog ( )
```

Source: classwmx3_api_1_1_log.html#a3b023a719a1b5b90bb9ecdbd51f29a56

Start logging data to the API log.

Remarks

This function starts logging data to the API log file.

The SetApiLog function must be called before calling this function to set the API log parameters and allocate the buffer memory.

See also Saving the API Log File
