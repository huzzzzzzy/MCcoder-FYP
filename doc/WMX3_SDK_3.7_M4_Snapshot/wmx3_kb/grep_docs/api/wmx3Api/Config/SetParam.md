# wmx3Api::Config::SetParam

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::SetParam
- SetParam
- wmx3Api::Config
- WMX3APIFUNC SetParam(SystemParam *pParam, SystemParam *pParamError = NULL);
- Config
- WMX3APIFUNC SetParam(int axis, SystemParam *pParam, SystemParam *pParamError = NULL);

## Signatures

```cpp
WMX3APIFUNC SetParam ( SystemParam * pParam , SystemParam * pParamError = NULL )
```

```cpp
WMX3APIFUNC SetParam ( int axis , SystemParam * pParam , SystemParam * pParamError = NULL )
```

## Overload 1

```cpp
WMX3APIFUNC SetParam ( SystemParam * pParam , SystemParam * pParamError = NULL )
```

Source: classwmx3_api_1_1_config.html#a61ce281e23455c83db99821e67307d4a

Set system parameter settings for all axes.

Parameters [in] pParam A pointer to an object of the SystemParam class that contains the parameter settings to set. [out] pParamError An optional argument that returns which parameters were invalid. Each value inside the SystemParam object
that is passed to this argument will contain 0 if that parameter was valid and 1 if that parameter was invalid.

See also Parameters - Overview

## Overload 2

```cpp
WMX3APIFUNC SetParam ( int axis , SystemParam * pParam , SystemParam * pParamError = NULL )
```

Source: classwmx3_api_1_1_config.html#aaedf04f97e4ff862689abef5588847ef

Set system parameter settings for a single axis.

Parameters [in] axis The axis to set the parameters. [in] pParam A pointer to an object of the SystemParam class that contains the parameter settings to set. Although this object contains parameter settings for every axis, only the
parameters of the specified axis will be applied. [out] pParamError An optional argument that returns which parameters were invalid. Each value inside the SystemParam object that is passed to this argument will contain 0 if that parameter
was valid and 1 if that parameter was invalid. Only the parameter values corresponding to the specified axis will be modified this way.

Remarks

This function will not set parameters that are common to all axes, such as enableFlightRecorder and enableEStopSignal . It will set axis-specific parameters in the FlightRecorderParam and EmergencyStopParam classes such as
collectAxisFlightRecorderData and eStopDec .

See also Parameters - Overview
