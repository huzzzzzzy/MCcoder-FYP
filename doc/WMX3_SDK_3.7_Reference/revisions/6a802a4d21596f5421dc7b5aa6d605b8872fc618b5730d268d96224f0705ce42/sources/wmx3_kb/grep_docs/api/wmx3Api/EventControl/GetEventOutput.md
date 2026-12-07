# wmx3Api::EventControl::GetEventOutput

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::EventControl

Aliases:
- wmx3Api::EventControl::GetEventOutput
- GetEventOutput
- WMX3APIFUNC GetEventOutput(int id, EventOutput* pEventOutput);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC GetEventOutput ( int id , EventOutput * pEventOutput )
```

## Documentation

```cpp
WMX3APIFUNC GetEventOutput ( int id , EventOutput * pEventOutput )
```

Source: classwmx3_api_1_1_event_control.html#a4f04daa1da9c83f0ad8c4237f9551ad9

This function gets the output function of an event.

Parameters [in] id The event identification number of the event. [out] pEventOutput A pointer to an EventOutput class object that will contain the event output function.

Remarks

This function gets the input function of an event. The event must be first defined with the SetEvent function.
