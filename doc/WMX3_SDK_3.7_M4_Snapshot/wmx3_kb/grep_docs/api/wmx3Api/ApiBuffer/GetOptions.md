# wmx3Api::ApiBuffer::GetOptions

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ApiBuffer
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBuffer::GetOptions
- GetOptions
- WMX3APIFUNC GetOptions(unsigned int channel, ApiBufferOptions *pOptions);
- wmx3Api::ApiBuffer
- ApiBuffer

## Signatures

```cpp
WMX3APIFUNC GetOptions ( unsigned int channel , ApiBufferOptions * pOptions )
```

## Documentation

```cpp
WMX3APIFUNC GetOptions ( unsigned int channel , ApiBufferOptions * pOptions )
```

Source: classwmx3_api_1_1_api_buffer.html#ab7ff0a8735e2c54c6155a55a8ac83dd7

Get the currently applied options for an API buffer.

Parameters [in] channel The API buffer channel to get the options. [out] pOptions A pointer to an object of the ApiBufferOptions class that will contain the execution options for the API buffer.

Remarks

This function will get the currently applied execution options of an API buffer channel. The execution options are set using the SetOptions function.

If this function is called before calling the SetOptions function, the default execution options will be returned.

## SDK 3.7 项目用法

- [buffer](../../../guide/sdk37-compat/buffer.md)
