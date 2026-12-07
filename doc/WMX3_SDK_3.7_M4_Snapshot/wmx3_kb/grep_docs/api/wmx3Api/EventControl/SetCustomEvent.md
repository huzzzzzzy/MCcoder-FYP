# wmx3Api::EventControl::SetCustomEvent

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::SetCustomEvent
- SetCustomEvent
- WMX3APIFUNC SetCustomEvent(int* pId, int inputModuleId, void* pInputData, int inputDataSize, int outputModuleId, void* pOutputData, int outputDataSize, int id, CustomEventOption* pOption = NULL);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC SetCustomEvent ( int * pId , int inputModuleId , void * pInputData , int inputDataSize , int outputModuleId , void * pOutputData , int outputDataSize , int id , CustomEventOption * pOption = NULL )
```

## Documentation

```cpp
WMX3APIFUNC SetCustomEvent ( int * pId , int inputModuleId , void * pInputData , int inputDataSize , int outputModuleId , void * pOutputData , int outputDataSize , int id , CustomEventOption * pOption = NULL )
```

Source: classwmx3_api_1_1_event_control.html#a31e35b038cadc698c9e92acc9653706e

Reserved.

Parameters [out] pId A pointer to an int variable that will contain the event identification number of the new event if the new event is successfully created. The event identification number identifies an event and is passed as arguments to
several event command APIs. No two events will have the same event identification number. [in] inputModuleId The ID of the module that defines the class inheriting EventInput passed to pInputData. [in] pInputData A pointer to an object of a
class that inherits the EventInput class. [in] inputDataSize The size of the object passed to pInputData, in bytes. [in] outputModuleId The ID of the module that defines the class inheriting EventOutput passed to pOutputData. [in]
pOutputData A pointer to an object of a class that inherits the EventOutput class. [in] outputDataSize The size of the object passed to pOutputData, in bytes. [in] id The identification number that is requested by the new event. If this
identification number is in use by another event, the IDInUse error will be returned. If this function succeeds, the pId argument will return this value. This value must be at least 0 and less than maxEvents . [in] pOption An optional
parameter that is a pointer to an object of the EventOption class and specifies additional options to apply to the event.
