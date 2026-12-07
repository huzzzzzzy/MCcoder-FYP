# wmx3Api::ApiBuffer::HaltMultipleChannel

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ApiBuffer
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBuffer::HaltMultipleChannel
- HaltMultipleChannel
- wmx3Api::ApiBuffer
- ApiBuffer

## Signatures

```cpp
WMX3APIFUNC HaltMultipleChannel ( ApiBufferChannelSelection * pChannelSelection )
```

## Documentation

```cpp
WMX3APIFUNC HaltMultipleChannel ( ApiBufferChannelSelection * pChannelSelection )
```

Source: classwmx3_api_1_1_api_buffer.html#a387c00921e20522176d0e9345086e456

Halt multiple API buffer channels.

Parameters [in] pChannelSelection A pointer to a ApiBufferChannelSelection object that specifies the API buffer channels to halt.

Remarks

This function is similar to Halt , except it halts multiple API buffer channels at once.

When multiple API buffer channels should be stopped at the same time, this function should be used instead of calling Halt for each channel, as Halt is blocking and there will be an approximately 1ms delay between when subsequent API buffer
channels stop. When this function is used, all the specified API buffer channels will stop typically within one cycle of each other. However, this function does not guarantee that all the specified API buffer channels stop in the same
cycle.

This function will block until all the specified API buffer channels stop (typically for 1ms). At the time that this function returns without any errors, any other function in this class can be called assuming that all the specified API
buffer channels have stopped executing APIs.

## SDK 3.7 项目用法

- [buffer](../../../guide/sdk37-compat/buffer.md)
