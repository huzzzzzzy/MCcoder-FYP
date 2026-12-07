# wmx3Api::EventControl::SetEvent

Kind: method family
Owner: wmx3Api::EventControl
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::EventControl::SetEvent
- SetEvent
- wmx3Api::EventControl

## Signatures

```cpp
WMX3APIFUNC SetEvent(int* pId, EventInput *pEventInput, EventOutput *pEventOutput, EventOption* pOption = NULL);
```

```cpp
WMX3APIFUNC SetEvent(int* pId, EventInput *pEventInput, EventOutput *pEventOutput, int id, EventOption* pOption = NULL);
```

```cpp
WMX3APIFUNC SetEvent(int *pId, Event *pEventData);
```

```cpp
WMX3APIFUNC SetEvent(int *pId, Event *pEventData, int id);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `EventApi.h` 第 916 行，探针 `p0029`。
- `EventApi.h` 第 917 行，探针 `p0030`。
- `EventApi.h` 第 949 行，探针 `p0031`。
- `EventApi.h` 第 952 行，探针 `p0032`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明 1



Source: classwmx3_api_1_1_event_control.html#af06c88e07771c3787ca819d412b0185a

Set an event. This function is deprecated and is replaced by the SetEvent function. This function will be removed in a future version.

Parameters [out] pId A pointer to an int variable that will contain the event identification number of the new event if the new event is successfully created. The event identification number identifies an event and is passed as arguments to
several event command APIs. No two events will have the same event identification number. [in] pEventData A pointer to an Event class object that defines the event.

Remarks

Events consist of two parts: an input function (the condition) and the output function (the action). When the condition is satisfied, the action will be executed.

Once the output function is triggered, it cannot be triggered again until the input function becomes FALSE and then TRUE again. When the EnableEvent function is called for an event, the state of the event will be reset so that it may be
triggered again immediately.

Events are evaluated in the order of the identification numbers once every communication cycle.

This function returns the ID number of the event. Each event has a unique ID number. However, once an event is deleted, the ID number of that event may be reused by a subsequently defined event. The event ID number is required to obtain the
event status with the GetEvent function.

See Event for additional information regarding the types of events that may be defined.


## 继承说明 2



Source: classwmx3_api_1_1_event_control.html#ac6d2ad5a05754e6af2df2e47b8ad4a9f

Set an event. This function is deprecated and is replaced by the SetEvent function. This function will be removed in a future version.

Parameters [out] pId A pointer to an int variable that will contain the event identification number of the new event if the new event is successfully created. The event identification number identifies an event and is passed as arguments to
several event command APIs. No two events will have the same event identification number. [in] pEventData A pointer to an Event class object that defines the event. [in] id The identification number that is requested by the new event. If
this identification number is in use by another event, the IDInUse error will be returned. If this function succeeds, the pId argument will return this value. This value must be at least 0 and less than maxEvents .

Remarks

This function is an overloaded function of SetEvent that allows the event identification number of the new event to be specified. If the event identification number is in use by another event or is out of range, this function will return an
error.

This function is useful when the value returned by pId is difficult to read, such as when executing this function with the ApiBuffer class.


## 继承说明 3



Source: classwmx3_api_1_1_event_control.html#a15ccd49bd681e493b3a0a973eb26e429

Set an event.

Parameters [out] pId A pointer to an int variable that will contain the event identification number of the new event if the new event is successfully created. The event identification number identifies an event and is passed as arguments to
several event command APIs. No two events will have the same event identification number. [in] pEventInput A pointer to an object of a class that extends the EventInput class that defines the event input function. [in] pEventOutput A
pointer to an object of a class that extends the EventOutput class that defines the event output function. [in] pOption An optional parameter that is a pointer to an object of the EventOption class and specifies additional options to apply
to the event.

Remarks

Events consist of two parts: an input function (the condition) and the output function (the action). When the condition is satisfied, the action will be executed.

The event input function is defined by a class that inherits the EventInput class. Each module defines up to one such class. For example, the CoreMotion module defines the CoreMotionEventInput class, which can be used to specify one of
several event inputs.

Similarly, the event output function is defined by a class that inherits the EventOutput class. Each module defines up to one such class. For example, the CoreMotion module defines the CoreMotionEventOutput class, which can be used to
specify one of several event outputs.

Once the output function is triggered, it cannot be triggered again until the input function becomes FALSE and then TRUE again. When the EnableEvent function is called for an event, the state of the event will be reset so that it may be
triggered again.

Events are evaluated every communication cycle in the order of the identification numbers by the module that defines the event.

This function returns the ID number of the event. Each event has a unique ID number. However, once an event is deleted, the ID number of that event may be reused by a subsequently defined event. The event ID number is required to obtain the
event status with the GetEvent function.

See also Events


## 继承说明 4



Source: classwmx3_api_1_1_event_control.html#a88b614eac52b08c2e8969b7327b4632d

Set an event.

Parameters [out] pId A pointer to an int variable that will contain the event identification number of the new event if the new event is successfully created. The event identification number identifies an event and is passed as arguments to
several event command APIs. No two events will have the same event identification number. [in] pEventInput A pointer to an object of a class that extends the EventInput class that defines the event input function. [in] pEventOutput A
pointer to an object of a class that extends the EventOutput class that defines the event output function. [in] id The identification number that is requested by the new event. If this identification number is in use by another event, the
IDInUse error will be returned. If this function succeeds, the pId argument will return this value. This value must be at least 0 and less than maxEvents . [in] pOption An optional parameter that is a pointer to an object of the EventOption
class and specifies additional options to apply to the event.

Remarks

This function is an overloaded function of SetEvent that allows the event identification number of the new event to be specified. If the event identification number is in use by another event or is out of range, this function will return an
error.

This function is useful when the value returned by pId is difficult to read, such as when executing this function with the ApiBuffer class.


## SDK 3.7 项目用法

- [event](../../../guide/sdk37-compat/event.md)
