# wmx3Api::EventControl::GetEventInput

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::GetEventInput
- GetEventInput
- WMX3APIFUNC GetEventInput(int id, EventInput* pEventInput);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC GetEventInput ( int id , EventInput * pEventInput )
```

## Documentation

```cpp
WMX3APIFUNC GetEventInput ( int id , EventInput * pEventInput )
```

Source: classwmx3_api_1_1_event_control.html#ac7209da7b07fa4b2c0f02656fe624440

This function gets the input function of an event.

Parameters [in] id The event identification number of the event. [out] pEventInput A pointer to an EventInput class object that will contain the event input function.

Remarks

This function gets the input function of an event. The event must be first defined with the SetEvent function.
