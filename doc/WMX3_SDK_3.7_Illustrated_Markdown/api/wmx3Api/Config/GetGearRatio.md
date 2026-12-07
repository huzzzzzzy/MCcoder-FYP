# wmx3Api::Config::GetGearRatio

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::Config

Aliases:
- wmx3Api::Config::GetGearRatio
- GetGearRatio
- WMX3APIFUNC GetGearRatio(int axis, double *pNumerator, double *pDenominator);
- wmx3Api::Config
- Config

## Signatures

```cpp
WMX3APIFUNC GetGearRatio ( int axis , double * pNumerator , double * pDenominator )
```

## Documentation

```cpp
WMX3APIFUNC GetGearRatio ( int axis , double * pNumerator , double * pDenominator )
```

Source: classwmx3_api_1_1_config.html#a7f7e04464d49040ee59b7362b82b02d4

Get the gear ratio of the axis.

This function gets the Gear Ratio Numerator and Gear Ratio Denominator parameters.

Parameters [in] axis The axis to get the gear ratio. [out] pNumerator A pointer to a double variable that will contain the numerator of the gear ratio. [out] pDenominator A pointer to a double variable that will contain the denominator of
the gear ratio.

See also Tutorial 4-3: User units
