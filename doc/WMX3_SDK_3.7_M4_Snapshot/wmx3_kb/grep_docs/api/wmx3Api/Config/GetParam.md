# wmx3Api::Config::GetParam

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::GetParam
- GetParam
- wmx3Api::Config
- WMX3APIFUNC GetParam(SystemParam *pParam);
- Config
- WMX3APIFUNC GetParam(int axis, SystemParam *pParam);

## Signatures

```cpp
WMX3APIFUNC GetParam ( SystemParam * pParam )
```

```cpp
WMX3APIFUNC GetParam ( int axis , SystemParam * pParam )
```

## Overload 1

```cpp
WMX3APIFUNC GetParam ( SystemParam * pParam )
```

Source: classwmx3_api_1_1_config.html#a56ac67c796103a3e52b6bffc25370e43

Get system parameter settings for all axes.

Parameters [out] pParam A pointer to an object of the SystemParam class that will contain the current parameter settings.

See also Parameters - Overview

## Overload 2

```cpp
WMX3APIFUNC GetParam ( int axis , SystemParam * pParam )
```

Source: classwmx3_api_1_1_config.html#aa510396b9377f429a89b9fda59ae9126

Get system parameter settings for a single axis.

Parameters [in] axis The axis to get the parameters. [out] pParam A pointer to an object of the SystemParam class that will contain the current parameter settings. Although this object contains parameter settings for every axis, only the
parameter values corresponding to the specified axis will be modified by this function.

Remarks

This function will not get parameters that are common to all axes, such as enableFlightRecorder and enableEStopSignal . It will get axis-specific parameters in the FlightRecorderParam and EmergencyStopParam classes such as
collectAxisFlightRecorderData and eStopDec .

See also Parameters - Overview
