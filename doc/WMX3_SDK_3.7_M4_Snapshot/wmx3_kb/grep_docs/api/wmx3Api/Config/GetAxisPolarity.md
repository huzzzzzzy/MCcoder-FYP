# wmx3Api::Config::GetAxisPolarity

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::GetAxisPolarity
- GetAxisPolarity
- WMX3APIFUNC GetAxisPolarity(int axis, char *pPolarity);
- wmx3Api::Config
- Config

## Signatures

```cpp
WMX3APIFUNC GetAxisPolarity ( int axis , char * pPolarity )
```

## Documentation

```cpp
WMX3APIFUNC GetAxisPolarity ( int axis , char * pPolarity )
```

Source: classwmx3_api_1_1_config.html#aab1f3a28f5b9371b0c46d347df744ef3

Get the axis polarity of an axis.

This function gets the Axis Polarity parameter.

Parameters [in] axis The axis to get the axis polarity. [out] pPolarity A pointer to a char variable that will contain the axis polarity.
