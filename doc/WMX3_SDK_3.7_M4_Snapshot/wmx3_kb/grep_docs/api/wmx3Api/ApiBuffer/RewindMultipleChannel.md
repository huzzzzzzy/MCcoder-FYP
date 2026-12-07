# wmx3Api::ApiBuffer::RewindMultipleChannel

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ApiBuffer
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBuffer::RewindMultipleChannel
- RewindMultipleChannel
- wmx3Api::ApiBuffer
- ApiBuffer

## Signatures

```cpp
WMX3APIFUNC RewindMultipleChannel ( ApiBufferChannelSelection * pChannelSelection )
```

## Documentation

```cpp
WMX3APIFUNC RewindMultipleChannel ( ApiBufferChannelSelection * pChannelSelection )
```

Source: classwmx3_api_1_1_api_buffer.html#af8ae0d13d802d9b610493441cd0cd80f

Rewind multiple API buffer channels.

Parameters [in] pChannelSelection A pointer to a ApiBufferChannelSelection object that specifies the API buffer channels to rewind.

Remarks

This function is similar to Rewind , except it rewinds multiple API buffer channels at once.

When multiple API buffer channels should be rewound at the same time, this function should be used instead of calling Rewind for each channel, as Rewind is blocking and there will be an approximately 1ms delay between when subsequent API
buffer channels are rewound. When this function is used, all the specified API buffer channels will be rewound typically within one cycle of each other. However, this function does not guarantee that all the specified API buffer channels
are rewound in the same cycle.

This function will block until all the specified API buffer channels are rewound (typically for 1ms). At the time that this function returns without any errors, any other function in this class can be called assuming that all the specified
API buffer channels have been rewound.

## SDK 3.7 项目用法

- [buffer](../../../guide/sdk37-compat/buffer.md)
