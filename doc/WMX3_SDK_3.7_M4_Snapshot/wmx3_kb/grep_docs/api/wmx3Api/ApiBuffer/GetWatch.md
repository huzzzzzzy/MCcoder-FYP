# wmx3Api::ApiBuffer::GetWatch

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ApiBuffer
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBuffer::GetWatch
- GetWatch
- WMX3APIFUNC GetWatch(unsigned int channel, ApiBufferWatch *pWatch);
- wmx3Api::ApiBuffer
- ApiBuffer

## Signatures

```cpp
WMX3APIFUNC GetWatch ( unsigned int channel , ApiBufferWatch * pWatch )
```

## Documentation

```cpp
WMX3APIFUNC GetWatch ( unsigned int channel , ApiBufferWatch * pWatch )
```

Source: classwmx3_api_1_1_api_buffer.html#a4a8956952b1de0e3f70b53478ffe26f0

Get watch options for an API buffer. The watch function will stop the buffer execution when an error is detected.

Parameters [in] channel The API buffer channel to get the watch options. [out] pWatch A pointer to an object of the ApiBufferWatch that will contain the watch options for the API buffer.

Remarks

This function will get the currently applied watch options of an API buffer channel. The watch options are set using the SetWatch function.

If this function is called before calling the SetWatch function, the default watch options will be returned.

## SDK 3.7 项目用法

- [buffer](../../../guide/sdk37-compat/buffer.md)
