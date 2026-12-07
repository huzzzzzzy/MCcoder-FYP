# wmx3Api::Compensation::DisableBacklashCompensation

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::Compensation

Aliases:
- wmx3Api::Compensation::DisableBacklashCompensation
- DisableBacklashCompensation
- WMX3APIFUNC DisableBacklashCompensation(int axis);
- wmx3Api::Compensation
- Compensation

## Signatures

```cpp
WMX3APIFUNC DisableBacklashCompensation ( int axis )
```

## Documentation

```cpp
WMX3APIFUNC DisableBacklashCompensation ( int axis )
```

Source: classwmx3_api_1_1_compensation.html#aaeed1f92a04cadee62c7704d0b229588

Disable backlash compensation.

Parameters [in] axis The axis to disable backlash compensation.

Remarks

This function disables backlash compensation for an axis. Backlash compensation can be enabled again using the EnableBacklashCompensation function.
