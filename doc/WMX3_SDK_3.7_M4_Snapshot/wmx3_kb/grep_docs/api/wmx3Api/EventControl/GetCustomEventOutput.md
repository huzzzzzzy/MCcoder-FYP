# wmx3Api::EventControl::GetCustomEventOutput

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::GetCustomEventOutput
- GetCustomEventOutput
- WMX3APIFUNC GetCustomEventOutput(int id, void* pOutputDataBuff, int outputDataBuffSize, int* pOutputDataSize, int* pModuleId);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC GetCustomEventOutput ( int id , void * pOutputDataBuff , int outputDataBuffSize , int * pOutputDataSize , int * pModuleId )
```

## Documentation

```cpp
WMX3APIFUNC GetCustomEventOutput ( int id , void * pOutputDataBuff , int outputDataBuffSize , int * pOutputDataSize , int * pModuleId )
```

Source: classwmx3_api_1_1_event_control.html#a7ee8181737a2aaa04cff75ba55ce0a76

Reserved.

Parameters [in] id The event identification number of the event. [out] pOutputDataBuff A pointer to a buffer that will contain an object of a class that inherits the EventOutput class. [in] outputDataBuffSize The size of the buffer passed
to pOutputDataBuff, in bytes. [out] pOutputDataSize A pointer to an int that will contain the size of the output data object, in bytes. [out] pModuleId A pointer to an int that will contain the module ID of the module that defines the
output data object.
