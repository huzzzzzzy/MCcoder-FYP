# wmx3Api::EventControl::GetEvent

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::GetEvent
- GetEvent
- wmx3Api::EventControl
- WMX3APIFUNC GetEvent(int id, EventInput <em>pEventInput, EventOutput *pEventOutput, EventOption</em> pOption = NULL);
- EventControl
- WMX3APIFUNC GetEvent(int id, Event *pEventData);

## Signatures

```cpp
WMX3APIFUNC GetEvent ( int id , EventInput * pEventInput , EventOutput * pEventOutput , EventOption * pOption = NULL )
```

```cpp
WMX3APIFUNC GetEvent ( int id , Event * pEventData )
```

## Overload 1

```cpp
WMX3APIFUNC GetEvent ( int id , Event * pEventData )
```

Source: classwmx3_api_1_1_event_control.html#a5f6f1d872d51c1d0e9e8a4831af1aff1

Get the parameters of an existing event. This function is deprecated and is replaced by the GetEvent function. This function will be removed in a future version.

Parameters [in] id The event identification number of the event. [out] pEventData A pointer to an Event class object that will contain the parameters of the event.

Remarks

This function reads the parameters of an existing event. The event is specified by the identification number.

The structs in the input and output unions of the returned Event class that contain the event parameters are determined by the values of inputFunction and outputFunction of Event .

## Overload 2

```cpp
WMX3APIFUNC GetEvent ( int id , EventInput * pEventInput , EventOutput * pEventOutput , EventOption * pOption = NULL )
```

Source: classwmx3_api_1_1_event_control.html#ab08501ef76ab7c14e6a8de6622a52f4d

Get the parameters of an event.

Parameters [in] id The event identification number of the event. [out] pEventInput A pointer to an object of a class that extends the EventInput class that will contain the event input function. The class must match the class that was used
to set the event input function. [out] pEventOutput A pointer to an object of a class that extends the EventOutput class that will contain the event output function. The class must match the class that was used to set the event output
function. [out] pOption An optional pointer to an object of the EventOption class that will contain the option settings of the event.

Remarks

This function gets the parameters of an event that was defined by SetEvent and other functions.

The objects passed to the pEventInput and pEventOutput arguments must match the classes that were used to define the input function and output function. If the classes are not matched, the EventInputModuleIdNotMatched or
EventOutputModuleIdNotMatched error is returned.
