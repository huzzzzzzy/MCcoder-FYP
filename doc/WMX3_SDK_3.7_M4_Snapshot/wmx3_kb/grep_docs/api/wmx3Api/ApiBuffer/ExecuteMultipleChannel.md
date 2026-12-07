# wmx3Api::ApiBuffer::ExecuteMultipleChannel

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ApiBuffer
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBuffer::ExecuteMultipleChannel
- ExecuteMultipleChannel
- wmx3Api::ApiBuffer
- ApiBuffer

## Signatures

```cpp
WMX3APIFUNC ExecuteMultipleChannel ( ApiBufferChannelSelection * pChannelSelection )
```

## Documentation

```cpp
WMX3APIFUNC ExecuteMultipleChannel ( ApiBufferChannelSelection * pChannelSelection )
```

Source: classwmx3_api_1_1_api_buffer.html#a567a340657b6d0899503aac808c0fb22

Execute multiple API buffer channels.

Parameters [in] pChannelSelection A pointer to a ApiBufferChannelSelection object that specifies the API buffer channels to execute.

Remarks

This function is similar to Execute , except it executes multiple API buffer channels at once.

When multiple API buffer channels should be started at the same time, this function should be used instead of calling Execute for each channel, as Execute is blocking and there will be an approximately 1ms delay between when subsequent API
buffer channels start. When this function is used, all the specified API buffer channels will start typically within one cycle of each other. However, this function does not guarantee that all the specified API buffer channels start in the
same cycle.

This function will block until all the specified API buffer channels start (typically for 1ms). At the time that this function returns without any errors, any other function in this class can be called assuming that all the specified API
buffer channels have started executing APIs.

## SDK 3.7 项目用法

- [buffer](../../../guide/sdk37-compat/buffer.md)
