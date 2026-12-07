# wmx3Api::ApiBuffer::ClearMultipleChannel

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ApiBuffer
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBuffer::ClearMultipleChannel
- ClearMultipleChannel
- wmx3Api::ApiBuffer
- ApiBuffer

## Signatures

```cpp
WMX3APIFUNC ClearMultipleChannel ( ApiBufferChannelSelection * pChannelSelection )
```

## Documentation

```cpp
WMX3APIFUNC ClearMultipleChannel ( ApiBufferChannelSelection * pChannelSelection )
```

Source: classwmx3_api_1_1_api_buffer.html#a8646d7ff09b9e045d8d129e8d722e7a8

Clear multiple API buffer channels.

Parameters [in] pChannelSelection A pointer to a ApiBufferChannelSelection object that specifies the API buffer channels to clear.

Remarks

This function is similar to Clear , except it clears multiple API buffer channels at once.

When multiple API buffer channels should be cleared at the same time, this function should be used instead of calling Clear for each channel, as Clear is blocking and there will be an approximately 1ms delay between when subsequent API
buffer channels are cleared. When this function is used, all the specified API buffer channels will be cleared typically within one cycle of each other. However, this function does not guarantee that all the specified API buffer channels
are cleared in the same cycle.

This function will block until all the specified API buffer channels are cleared (typically for 1ms). At the time that this function returns without any errors, any other function in this class can be called assuming that all the specified
API buffer channels have been cleared.

## SDK 3.7 项目用法

- [buffer](../../../guide/sdk37-compat/buffer.md)
