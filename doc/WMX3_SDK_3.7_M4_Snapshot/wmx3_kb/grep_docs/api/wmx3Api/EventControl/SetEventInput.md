# wmx3Api::EventControl::SetEventInput

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::SetEventInput
- SetEventInput
- WMX3APIFUNC SetEventInput(int id, EventInput *pEventInput);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC SetEventInput ( int id , EventInput * pEventInput )
```

## Documentation

```cpp
WMX3APIFUNC SetEventInput ( int id , EventInput * pEventInput )
```

Source: classwmx3_api_1_1_event_control.html#ad8d289d80a1c89128641039a8531f844

This function sets the input function of an event.

Parameters [in] id The event identification number of the event. [in] pEventInput A pointer to an EventInput class object that defines the event input function.

Remarks

This function sets the input function of an event. The event must be first defined with the SetEvent function.
