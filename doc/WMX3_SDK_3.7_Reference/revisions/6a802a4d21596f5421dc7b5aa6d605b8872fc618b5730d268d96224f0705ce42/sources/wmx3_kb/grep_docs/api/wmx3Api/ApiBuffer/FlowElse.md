# wmx3Api::ApiBuffer::FlowElse

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment
Reference scope: project SDK 3.7


Kind: method family
Owner: wmx3Api::ApiBuffer

Aliases:
- wmx3Api::ApiBuffer::FlowElse
- FlowElse
- WMX3APIFUNC FlowElse();
- wmx3Api::ApiBuffer
- ApiBuffer

## Signatures

```cpp
WMX3APIFUNC FlowElse ( )
```

## Documentation

```cpp
WMX3APIFUNC FlowElse ( )
```

Source: classwmx3_api_1_1_api_buffer.html#a109a58df2e991c6470197ec17e204bf0

Add an "Else" command to an API buffer.

Remarks

This API may be added to an API buffer that is recording. This API will not have any effect when called while the device is not recording to an API buffer channel.

This command can be added between an "If" command and an "End If" command.

When this function is executed from inside an API buffer, all APIs between this command and the next "End If" command will be executed only if the preceding "If" or "Else If" command evaluates to FALSE. If the preceding "If" or "Else If"
command evaluates to TRUE, then all APIs between this command and the next "End If" command will be skipped.

## SDK 3.7 项目用法

- [buffer](../../../guide/sdk37-compat/buffer.md)
