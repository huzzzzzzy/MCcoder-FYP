# wmx3Api::ApiBuffer::Rewind

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ApiBuffer
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBuffer::Rewind
- Rewind
- WMX3APIFUNC Rewind(unsigned int channel);
- wmx3Api::ApiBuffer
- ApiBuffer

## Signatures

```cpp
WMX3APIFUNC Rewind ( unsigned int channel )
```

## Documentation

```cpp
WMX3APIFUNC Rewind ( unsigned int channel )
```

Source: classwmx3_api_1_1_api_buffer.html#ac235fca18a1d04775b8f7a757ea45c2e

Rewind an API buffer.

Parameters [in] channel The API buffer channel to rewind.

Remarks

If ApiBufferState is Active , this function rewinds the API buffer to the beginning and executes it as if Execute had been called.

If ApiBufferState is Stop , this function rewinds the API buffer to the beginning so that it may be executed again using Execute .

Also see API Buffer Statuses section for state transitions.

If APIs are dynamically added to the buffer as the buffer executes, it is possible for older API commands to become overwritten by new commands if the old command has already executed and the buffer has run out of space to add the new
command. If this occurs, the buffer cannot be rewound to the first command and the RewindFailedFirstCommandOverwritten error will be returned. The API buffer cannot be rewound until the buffer is cleared and a new API sequence recorded.

This function will block until the API buffer channel is rewound (typically for 1ms). At the time that this function returns without any errors, any other function in this class can be called assuming that the API buffer channel has been
rewound.

## SDK 3.7 项目用法

- [buffer](../../../guide/sdk37-compat/buffer.md)
