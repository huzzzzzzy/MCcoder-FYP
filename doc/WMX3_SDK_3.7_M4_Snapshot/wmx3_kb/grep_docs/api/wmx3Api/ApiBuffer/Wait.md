# wmx3Api::ApiBuffer::Wait

Kind: method family
Owner: wmx3Api::ApiBuffer
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::ApiBuffer::Wait
- Wait
- wmx3Api::ApiBuffer

## Signatures

```cpp
WMX3APIFUNC Wait(int axis);
```

```cpp
WMX3APIFUNC Wait(AxisSelection *pAxisSelection);
```

```cpp
WMX3APIFUNC Wait(ApiBufferCondition* condition);
```

```cpp
WMX3APIFUNC Wait(ApiBufferMultiCondition* multiCondition);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `ApiBufferApi.h` 第 369 行，探针 `p0089`。
- `ApiBufferApi.h` 第 370 行，探针 `p0090`。
- `ApiBufferApi.h` 第 371 行，探针 `p0091`。
- `ApiBufferApi.h` 第 372 行，探针 `p0092`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明 1



Source: classwmx3_api_1_1_api_buffer.html#ab2418a0e47fb254bd9f485747a942f70

Add a wait command to an API buffer.

Parameters [in] condition A pointer to a ApiBufferCondition that specifies the wait condition.

Remarks

This API may be added to an API buffer that is recording. This API will not have any effect when called while the device is not recording to an API buffer channel.

When this function is executed from inside an API buffer, the execution of APIs will stop until the specified condition is satisfied.

This function can add variable length delays in between API functions in the API buffer. For example, the API buffer can be programmed to execute the next API in the buffer when the motion command of an axis completes.

For ApiBufferCondition types with one or more axis parameters, this function will monitor the specified axes for errors. If any specified axis goes offline, generates an amp alarm, triggers a limit switch, or changes to servo off state, an
ServoOffline , AxisAmpAlarm , AxisSoftLimit , AxisNearLimit , AxisExternalLimit , AxisHardLimit , or ServoOff error code will be generated and logged in the ApiBufferStatus . If the stopOnError option is set to 1 and passed to the Execute
function, the API buffer execution will stop when this occurs.


## 继承说明 2



Source: classwmx3_api_1_1_api_buffer.html#a2575cb477eca122b4e45577c67f1693a

Add a wait command to an API buffer.

Parameters [in] pAxisSelection A set of axes to wait for.

Remarks

This API may be added to an API buffer that is recording. This API will not have any effect when called while the device is not recording to an API buffer channel.

When this function is executed from inside an API buffer, the execution of APIs will stop until all the axes in the specified set of axes are in the Idle operation state.

This function can delay the execution of the next API in the API buffer until the motion commands of multiple axes complete.

This function has the same effect as when the Wait(ApiBufferCondition* condition) function is called with the AxisIdle condition with the specified set of axes.

If any specified axis goes offline, generates an amp alarm, triggers a limit switch, or changes to servo off state, an ServoOffline , AxisAmpAlarm , AxisSoftLimit , AxisNearLimit , AxisExternalLimit , AxisHardLimit , or ServoOff error code
will be generated and logged in the ApiBufferStatus . If the stopOnError option was set to 1 when calling the Execute function, the API buffer execution will stop when this occurs.


## 继承说明 3



Source: classwmx3_api_1_1_api_buffer.html#a7f6670155c871d765af1a345c4ae201c

Add a wait command to an API buffer.

Parameters [in] axis The axis to wait to for.

Remarks

This API may be added to an API buffer that is recording. This API will not have any effect when called while the device is not recording to an API buffer channel.

When this function is executed from inside an API buffer, the execution of APIs will stop until the specified axis is in the Idle operation state.

This function can delay the execution of the next API in the API buffer until the motion command of an axis completes.

This function has the same effect as when the Wait(ApiBufferCondition* condition) function is called with the AxisIdle condition with the specified axis.

If the specified axis goes offline, generates an amp alarm, triggers a limit switch, or changes to servo off state, an ServoOffline , AxisAmpAlarm , AxisSoftLimit , AxisNearLimit , AxisExternalLimit , AxisHardLimit , or ServoOff error code
will be generated and logged in the ApiBufferStatus . If the stopOnError option was set to 1 when calling the Execute function, the API buffer execution will stop when this occurs.


## SDK 3.7 项目用法

- [buffer](../../../guide/sdk37-compat/buffer.md)
