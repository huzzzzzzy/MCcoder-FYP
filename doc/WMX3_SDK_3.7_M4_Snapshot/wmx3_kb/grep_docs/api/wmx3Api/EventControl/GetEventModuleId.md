# wmx3Api::EventControl::GetEventModuleId

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::GetEventModuleId
- GetEventModuleId
- WMX3APIFUNC GetEventModuleId(int id, int* pInputModuleId, int* pOutputModuleId);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC GetEventModuleId ( int id , int * pInputModuleId , int * pOutputModuleId )
```

## Documentation

```cpp
WMX3APIFUNC GetEventModuleId ( int id , int * pInputModuleId , int * pOutputModuleId )
```

Source: classwmx3_api_1_1_event_control.html#a095e2d03c579b88b9948144c57f945b0

Get the input function module ID and output function module ID of an existing event.

Parameters [in] id The event identification number of the event. [out] pInputModuleId A pointer to an int that will contain the module ID of the input function. [out] pOutputModuleId A pointer to an int that will contain the module ID of
the output function.

Remarks

This function reads the input function module ID and output function module ID of an event. The event is specified by the identification number.
