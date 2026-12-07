# wmx3Api::ApiBuffer::GetRecordingBufferChannel

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ApiBuffer
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBuffer::GetRecordingBufferChannel
- GetRecordingBufferChannel
- WMX3APIFUNC GetRecordingBufferChannel(int* channel, unsigned char* enable);
- wmx3Api::ApiBuffer
- ApiBuffer

## Signatures

```cpp
WMX3APIFUNC GetRecordingBufferChannel ( int * channel , unsigned char * enable )
```

## Documentation

```cpp
WMX3APIFUNC GetRecordingBufferChannel ( int * channel , unsigned char * enable )
```

Source: classwmx3_api_1_1_api_buffer.html#a07873f4410033cad3467bfc1c3877a16

Get the currently recording API buffer channel, if any.

Parameters [out] channel A pointer to an int that will contain the API buffer channel that is currently recording APIs through the device calling this function. This will contain -1 if this device is not recording APIs to an API buffer
channel. [out] enable A pointer to an unsigned char that will contain 1 if the device calling this function is currently recording APIs to an API buffer channel and 0 if not.

Remarks

This function can be used to obtain whether a device is currently recording APIs to the API buffer or executing them normally.

## SDK 3.7 项目用法

- [buffer](../../../guide/sdk37-compat/buffer.md)
