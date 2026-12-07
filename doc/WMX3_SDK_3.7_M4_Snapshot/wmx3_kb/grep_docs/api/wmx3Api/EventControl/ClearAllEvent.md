# wmx3Api::EventControl::ClearAllEvent

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::ClearAllEvent
- ClearAllEvent
- WMX3APIFUNC ClearAllEvent();
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC ClearAllEvent ( )
```

## Documentation

```cpp
WMX3APIFUNC ClearAllEvent ( )
```

Source: classwmx3_api_1_1_event_control.html#a64ff8e43ea5d8551b35f945c69ba8be7

Clear all existing events.

Remarks

This function permanently clears all existing events. All event identification numbers will be freed, and may be assigned to events defined later.

This function blocks execution and will return at the end of the next cyclic interrupt. If communication is stopped (and events are not being processed), this function is non-blocking and will clear all events immediately.
