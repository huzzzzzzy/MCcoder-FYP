# wmx3Api::Home::GetHomeData

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Home
Manual version: 3.6u1

Aliases:
- wmx3Api::Home::GetHomeData
- GetHomeData
- WMX3APIFUNC GetHomeData(HomeData *pHomeData);
- wmx3Api::Home
- Home

## Signatures

```cpp
WMX3APIFUNC GetHomeData ( HomeData * pHomeData )
```

## Documentation

```cpp
WMX3APIFUNC GetHomeData ( HomeData * pHomeData )
```

Source: classwmx3_api_1_1_home.html#a2f916375003f94c5a75a6137f3ef1d98

Get the homing related data for all axes.

Parameters [out] pHomeData A pointer to a HomeData object that will contain the homing related data for all axes.
