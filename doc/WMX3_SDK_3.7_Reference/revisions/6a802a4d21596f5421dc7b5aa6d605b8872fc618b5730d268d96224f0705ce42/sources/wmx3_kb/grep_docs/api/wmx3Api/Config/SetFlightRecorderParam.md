# wmx3Api::Config::SetFlightRecorderParam

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::Config

Aliases:
- wmx3Api::Config::SetFlightRecorderParam
- SetFlightRecorderParam
- WMX3APIFUNC SetFlightRecorderParam(FlightRecorderParam *pParam, FlightRecorderParam *pParamError = NULL);
- wmx3Api::Config
- Config

## Signatures

```cpp
WMX3APIFUNC SetFlightRecorderParam ( FlightRecorderParam * pParam , FlightRecorderParam * pParamError = NULL )
```

## Documentation

```cpp
WMX3APIFUNC SetFlightRecorderParam ( FlightRecorderParam * pParam , FlightRecorderParam * pParamError = NULL )
```

Source: classwmx3_api_1_1_config.html#af32a3058a04ac1221ca4c38befdabac7

Set flight recorder parameters.

Parameters [in] pParam A pointer to an object of the FlightRecorderParam class that contains the flight recorder parameters to apply. [out] pParamError An optional argument that returns which parameters were invalid. Each value inside the
FlightRecorderParam object that is passed to this argument will contain 0 if that parameter was valid and 1 if that parameter was invalid.

See also Parameters - Overview
