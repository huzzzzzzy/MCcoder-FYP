# wmx3Api::EventControl::SetCustomEventInput

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::EventControl

Aliases:
- wmx3Api::EventControl::SetCustomEventInput
- SetCustomEventInput
- WMX3APIFUNC SetCustomEventInput(int id, int moduleId, void* pInputData, int inputDataSize);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC SetCustomEventInput ( int id , int moduleId , void * pInputData , int inputDataSize )
```

## Documentation

```cpp
WMX3APIFUNC SetCustomEventInput ( int id , int moduleId , void * pInputData , int inputDataSize )
```

Source: classwmx3_api_1_1_event_control.html#a734e3d371862c0dcb39d296bf60a280e

Reserved.

Parameters [in] id The event identification number of the event. [in] moduleId The ID of the module that defines the class inheriting EventInput passed to pInputData. [in] pInputData A pointer to an object of a class that inherits the
EventInput class. [in] inputDataSize The size of the object passed to pInputData, in bytes.
