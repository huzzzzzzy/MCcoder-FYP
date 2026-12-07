# wmx3Api::ApiBuffer::USleep

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ApiBuffer
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBuffer::USleep
- USleep
- wmx3Api::ApiBuffer
- ApiBuffer

## Signatures

```cpp
WMX3APIFUNC USleep ( unsigned int microseconds )
```

## Documentation

```cpp
WMX3APIFUNC USleep ( unsigned int microseconds )
```

Source: classwmx3_api_1_1_api_buffer.html#afa2cc6e756d9a1e65e43a92e30d8d43c

Add a sleep command to an API buffer.

Parameters [in] microseconds The length of the sleep command in microseconds.

Remarks

This function is similar to the Sleep function, except the sleep time is specified in units of microseconds.

## SDK 3.7 项目用法

- [buffer](../../../guide/sdk37-compat/buffer.md)
