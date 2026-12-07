# wmx3Api::ApiBuffer::Clear

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ApiBuffer
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBuffer::Clear
- Clear
- WMX3APIFUNC Clear(unsigned int channel);
- wmx3Api::ApiBuffer
- ApiBuffer

## Signatures

```cpp
WMX3APIFUNC Clear ( unsigned int channel )
```

## Documentation

```cpp
WMX3APIFUNC Clear ( unsigned int channel )
```

Source: classwmx3_api_1_1_api_buffer.html#adee1e5e02afda6acb4a79c53d6fef81b

Clear an API buffer.

Parameters [in] channel The API buffer channel to clear.

Remarks

This function clears all APIs in the API buffer.

This function will block until the API buffer channel is cleared (typically for 1ms). At the time that this function returns without any errors, any other function in this class can be called assuming that the API buffer channel has been
cleared.

## SDK 3.7 项目用法

- [buffer](../../../guide/sdk37-compat/buffer.md)
