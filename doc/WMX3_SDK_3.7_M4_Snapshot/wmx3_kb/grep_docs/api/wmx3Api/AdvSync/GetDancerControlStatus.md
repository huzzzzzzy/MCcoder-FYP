# wmx3Api::AdvSync::GetDancerControlStatus

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::AdvSync
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvSync::GetDancerControlStatus
- GetDancerControlStatus
- wmx3Api::AdvSync

## Signatures

```cpp
WMX3APIFUNC GetDancerControlStatus ( int axis , DancerControlStatus * pDancerControlStatus )
```

## Documentation

```cpp
WMX3APIFUNC GetDancerControlStatus ( int axis , DancerControlStatus * pDancerControlStatus )
```

Source: classwmx3_api_1_1_adv_sync.html#a6184f31bbe6e4c87acbdd1daaac5d6c7

Get the dancer control status.

Parameters [in] axis The axis to get the dancer control status of. [out] pDancerControlStatus A pointer to a DancerControlStatus object that will contain the dancer control status for the specified axis.

Remarks

This function obtains the dancer control status of an axis executing dancer control. See DancerControlStatus for additional information regarding each status.
