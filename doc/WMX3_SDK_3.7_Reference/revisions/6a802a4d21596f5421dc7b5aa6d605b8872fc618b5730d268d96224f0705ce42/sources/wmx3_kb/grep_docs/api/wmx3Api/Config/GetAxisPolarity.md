# wmx3Api::Config::GetAxisPolarity

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::Config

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
