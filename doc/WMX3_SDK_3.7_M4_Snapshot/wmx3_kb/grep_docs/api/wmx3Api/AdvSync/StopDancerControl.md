# wmx3Api::AdvSync::StopDancerControl

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::AdvSync
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvSync::StopDancerControl
- StopDancerControl
- WMX3APIFUNC StopDancerControl(int axis);
- wmx3Api::AdvSync

## Signatures

```cpp
WMX3APIFUNC StopDancerControl ( int axis )
```

## Documentation

```cpp
WMX3APIFUNC StopDancerControl ( int axis )
```

Source: classwmx3_api_1_1_adv_sync.html#ab9dfa3339fecc402deffc22669d41c1d

Stop dancer control.

Parameters [in] axis The axis to stop dancer control.

Remarks

This function stops an axis executing dancer control. The axis will decelerate to a stop using the quick stop deceleration specified with Quick Stop Dec .
