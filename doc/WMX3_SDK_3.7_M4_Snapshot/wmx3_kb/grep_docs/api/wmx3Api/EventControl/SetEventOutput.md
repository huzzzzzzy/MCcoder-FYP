# wmx3Api::EventControl::SetEventOutput

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::SetEventOutput
- SetEventOutput
- WMX3APIFUNC SetEventOutput(int id, EventOutput *pEventOutput);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC SetEventOutput ( int id , EventOutput * pEventOutput )
```

## Documentation

```cpp
WMX3APIFUNC SetEventOutput ( int id , EventOutput * pEventOutput )
```

Source: classwmx3_api_1_1_event_control.html#af9044a52f39744a3b421c7518142778b

This function sets the output function of an event.

Parameters [in] id The event identification number of the event. [in] pEventOutput A pointer to an EventOutput class object that defines the event output function.

Remarks

This function sets the output function of an event. The event must be first defined with the SetEvent function.
