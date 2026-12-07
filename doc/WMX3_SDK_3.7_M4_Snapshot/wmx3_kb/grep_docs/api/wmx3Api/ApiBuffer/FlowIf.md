# wmx3Api::ApiBuffer::FlowIf

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ApiBuffer
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBuffer::FlowIf
- FlowIf
- WMX3APIFUNC FlowIf(ApiBufferCondition* condition, ApiBufferCondition* wait = NULL);
- wmx3Api::ApiBuffer
- ApiBuffer

## Signatures

```cpp
WMX3APIFUNC FlowIf ( ApiBufferCondition * condition , ApiBufferCondition * wait = NULL )
```

## Documentation

```cpp
WMX3APIFUNC FlowIf ( ApiBufferCondition * condition , ApiBufferCondition * wait = NULL )
```

Source: classwmx3_api_1_1_api_buffer.html#a121dec4b4539d566157b8e7c57b58b22

Add an "If" command to an API buffer.

Parameters [in] condition A pointer to a ApiBufferCondition that specifies the "If" condition. [in] wait An optional parameter that specifies the condition at which the "If" condition is evaluated. If not specified, or if set to the default
value of NULL, the condition will be evaluated immediately when the "If" command is encountered during the execution of the API buffer.

Remarks

This API may be added to an API buffer that is recording. This API will not have any effect when called while the device is not recording to an API buffer channel.

When this function is executed from inside an API buffer, the specified condition will be evaluated. If the condition evaluates to FALSE, all APIs in the API buffer sequence until the next "Else", "Else If", or "End If" command will be
skipped. If the condition evaluates to TRUE, all APIs in the API buffer sequence until the next "Else", "Else If", or "End If" command will be executed normally.

"If" commands may be nested up to 100 levels. For example, the following sequence is allowed:

If If If Else EndIf Else If Else EndIf EndIf EndIf

An additional "wait" condition may be specified. If a "wait" condition is specified, the condition for the "If" command is only evaluated when the "wait" condition becomes TRUE. While the "wait" condition is FALSE, the execution of the API
buffer sequence will stop and the evaluation of the "If" condition will be deferred.

## SDK 3.7 项目用法

- [buffer](../../../guide/sdk37-compat/buffer.md)
