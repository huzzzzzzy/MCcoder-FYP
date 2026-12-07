# wmx3Api::ApiBuffer::FlowElseIf

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ApiBuffer
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBuffer::FlowElseIf
- FlowElseIf
- WMX3APIFUNC FlowElseIf(ApiBufferCondition* condition);
- wmx3Api::ApiBuffer
- ApiBuffer

## Signatures

```cpp
WMX3APIFUNC FlowElseIf ( ApiBufferCondition * condition )
```

## Documentation

```cpp
WMX3APIFUNC FlowElseIf ( ApiBufferCondition * condition )
```

Source: classwmx3_api_1_1_api_buffer.html#a15fdce9aba9129da2960f32c8746ed42

Add an "Else If" command to an API buffer.

Parameters [in] condition A pointer to a ApiBufferCondition that specifies the "Else If" condition.

Remarks

This API may be added to an API buffer that is recording. This API will not have any effect when called while the device is not recording to an API buffer channel.

This command can be added between an "If" command and an "End If" command, and before any "Else" commands.

When this function is executed from inside an API buffer, the specified condition will be evaluated. If the condition evaluates to FALSE, all APIs in the API buffer sequence until the next "Else" or "End If" command will be skipped. If the
condition evaluates to TRUE, all APIs in the API buffer sequence until the next "Else" or "End If" command will be executed normally.

## SDK 3.7 项目用法

- [buffer](../../../guide/sdk37-compat/buffer.md)
