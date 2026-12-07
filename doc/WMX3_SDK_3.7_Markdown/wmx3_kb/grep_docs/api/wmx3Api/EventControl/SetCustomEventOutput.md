# wmx3Api::EventControl::SetCustomEventOutput

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::EventControl

Aliases:
- wmx3Api::EventControl::SetCustomEventOutput
- SetCustomEventOutput
- WMX3APIFUNC SetCustomEventOutput(int id, int moduleId, void* pOutputData, int outputDataSize);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC SetCustomEventOutput ( int id , int moduleId , void * pOutputData , int outputDataSize )
```

## Documentation

```cpp
WMX3APIFUNC SetCustomEventOutput ( int id , int moduleId , void * pOutputData , int outputDataSize )
```

Source: classwmx3_api_1_1_event_control.html#a1c5781677112a03b0180a279d8408a0e

Reserved.

Parameters [in] id The event identification number of the event. [in] moduleId The ID of the module that defines the class inheriting EventOutput passed to pOutputData. [in] pOutputData A pointer to an object of a class that inherits the
EventOutput class. [in] outputDataSize The size of the object passed to pOutputData, in bytes.
