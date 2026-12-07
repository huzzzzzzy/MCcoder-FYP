# wmx3Api::Config::GetMovingAverageProfileTime

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::GetMovingAverageProfileTime
- GetMovingAverageProfileTime
- WMX3APIFUNC GetMovingAverageProfileTime(int axis, double *pMilliseconds);
- wmx3Api::Config
- Config

## Signatures

```cpp
WMX3APIFUNC GetMovingAverageProfileTime ( int axis , double * pMilliseconds )
```

## Documentation

```cpp
WMX3APIFUNC GetMovingAverageProfileTime ( int axis , double * pMilliseconds )
```

Source: classwmx3_api_1_1_config.html#a6a94121ee647c77c6dd415ad8d3f09d1

Get the moving average profile time parameter of an axis.

This function gets the Global Moving Average Profile Time Milliseconds parameter.

Parameters [in] axis The axis to get the moving average profile time. [out] pMilliseconds A pointer to a double variable that will contain the moving average profile time.
