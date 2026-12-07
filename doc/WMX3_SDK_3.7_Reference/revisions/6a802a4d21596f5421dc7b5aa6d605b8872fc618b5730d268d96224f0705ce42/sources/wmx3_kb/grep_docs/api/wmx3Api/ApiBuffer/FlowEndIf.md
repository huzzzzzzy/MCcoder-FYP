# wmx3Api::ApiBuffer::FlowEndIf

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment
Reference scope: project SDK 3.7


Kind: method family
Owner: wmx3Api::ApiBuffer

Aliases:
- wmx3Api::ApiBuffer::FlowEndIf
- FlowEndIf
- WMX3APIFUNC FlowEndIf();
- wmx3Api::ApiBuffer
- ApiBuffer

## Signatures

```cpp
WMX3APIFUNC FlowEndIf ( )
```

## Documentation

```cpp
WMX3APIFUNC FlowEndIf ( )
```

Source: classwmx3_api_1_1_api_buffer.html#a7e4bb15af01af0a0859afd17c0a46c18

Add an "End If" command to an API buffer.

Remarks

This API may be added to an API buffer that is recording. This API will not have any effect when called while the device is not recording to an API buffer channel.

This command designates the end of an "If"..."Else If"..."Else"..."End If" sequence. APIs in the API buffer after this command will be executed normally.

## SDK 3.7 项目用法

- [buffer](../../../guide/sdk37-compat/buffer.md)
