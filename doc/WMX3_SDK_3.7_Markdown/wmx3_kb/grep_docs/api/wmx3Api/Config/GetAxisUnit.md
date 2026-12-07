# wmx3Api::Config::GetAxisUnit

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::Config

Aliases:
- wmx3Api::Config::GetAxisUnit
- GetAxisUnit
- WMX3APIFUNC GetAxisUnit(int axis, double *pUnit);
- wmx3Api::Config
- Config

## Signatures

```cpp
WMX3APIFUNC GetAxisUnit ( int axis , double * pUnit )
```

## Documentation

```cpp
WMX3APIFUNC GetAxisUnit ( int axis , double * pUnit )
```

Source: classwmx3_api_1_1_config.html#a851afc91ed96fe78867a6957781e9738

Get the axis unit parameter of an axis.

This function gets the Axis Unit parameter.

Parameters [in] axis The axis to get the axis unit. [out] pUnit A pointer to a double that will contain the axis unit.
