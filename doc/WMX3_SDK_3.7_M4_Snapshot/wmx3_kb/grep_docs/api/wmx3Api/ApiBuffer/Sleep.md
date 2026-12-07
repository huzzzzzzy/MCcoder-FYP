# wmx3Api::ApiBuffer::Sleep

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ApiBuffer
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBuffer::Sleep
- Sleep
- WMX3APIFUNC Sleep(unsigned int milliseconds);
- wmx3Api::ApiBuffer
- ApiBuffer

## Signatures

```cpp
WMX3APIFUNC Sleep ( unsigned int milliseconds )
```

## Documentation

```cpp
WMX3APIFUNC Sleep ( unsigned int milliseconds )
```

Source: classwmx3_api_1_1_api_buffer.html#ac60dbd4f043ac3efb947de70be1d591c

Add a sleep command to an API buffer.

Parameters [in] milliseconds The length of the sleep command in milliseconds.

Remarks

This API may be added to an API buffer that is recording. This API will not have any effect when called while the device is not recording to an API buffer channel.

When this function is executed from inside an API buffer, the execution of the API buffer will stop for the specified amount of time.

This function can add delays in between API functions in the API buffer.

## SDK 3.7 项目用法

- [buffer](../../../guide/sdk37-compat/buffer.md)
