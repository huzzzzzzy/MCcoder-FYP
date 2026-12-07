# wmx3Api::EventControl::GetCustomEventInput

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::GetCustomEventInput
- GetCustomEventInput
- WMX3APIFUNC GetCustomEventInput(int id, void* pInputDataBuff, int inputDataBuffSize, int* pInputDataSize, int* pModuleId);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC GetCustomEventInput ( int id , void * pInputDataBuff , int inputDataBuffSize , int * pInputDataSize , int * pModuleId )
```

## Documentation

```cpp
WMX3APIFUNC GetCustomEventInput ( int id , void * pInputDataBuff , int inputDataBuffSize , int * pInputDataSize , int * pModuleId )
```

Source: classwmx3_api_1_1_event_control.html#a3ff2ebdb928ed92719676379ec5640ba

Reserved.

Parameters [in] id The event identification number of the event. [out] pInputDataBuff A pointer to a buffer that will contain an object of a class that inherits the EventInput class. [in] inputDataBuffSize The size of the buffer passed to
pInputDataBuff, in bytes. [out] pInputDataSize A pointer to an int that will contain the size of the input data object, in bytes. [out] pModuleId A pointer to an int that will contain the module ID of the module that defines the input data
object.
