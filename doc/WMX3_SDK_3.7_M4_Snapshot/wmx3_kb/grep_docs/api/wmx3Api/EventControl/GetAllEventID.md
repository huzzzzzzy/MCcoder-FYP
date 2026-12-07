# wmx3Api::EventControl::GetAllEventID

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::GetAllEventID
- GetAllEventID
- WMX3APIFUNC GetAllEventID (AllEventID *pEventIdData, int filterInputModuleId=-1, int filterOutputModuleId=-1);
- WMX3APIFUNC GetAllEventID(AllEventID *pEventIdData, int filterInputModuleId = -1, int filterOutputModuleId = -1);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC GetAllEventID ( AllEventID * pEventIdData , int filterInputModuleId = -1 , int filterOutputModuleId = -1 )
```

## Documentation

```cpp
WMX3APIFUNC GetAllEventID ( AllEventID * pEventIdData , int filterInputModuleId = -1 , int filterOutputModuleId = -1 )
```

Source: classwmx3_api_1_1_event_control.html#a1dd8b1e31bb76c042d25bd2f84be732a

Get the IDs of all existing events.

Parameters [out] pEventIdData A pointer to an AllEventID class object that will contain the id of all existing events. [in] filterInputModuleId An optional parameter that will modify the function to only obtain events with input functions
defined by the specified ModuleId . [in] filterOutputModuleId An optional parameter that will modify the function to only obtain events with output functions defined by the specified ModuleId .

Remarks

This function obtains the IDs of all events that are currently defined. The IDs may be passed to other functions that reference event IDs. For example, an event ID may be passed to the GetEvent API function to obtain further information
about that event.
