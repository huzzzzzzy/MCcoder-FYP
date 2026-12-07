# wmx3Api::AdvSync::StopDancerControl

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::AdvSync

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
