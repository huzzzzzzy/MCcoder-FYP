# wmx3Api::Config::Import

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::Import
- Import
- wmx3Api::Config
- WMX3APIFUNC Import(char *pPath, SystemParam *pParam);
- Config
- WMX3APIFUNC Import(wchar_t *pPath, SystemParam *pParam);
- WMX3APIFUNC Import(char *pPath, AxisParam *pAxisParam);
- WMX3APIFUNC Import(wchar_t *pPath, AxisParam *pAxisParam);
- WMX3APIFUNC Import(char *pPath, SystemParam *pParam, AxisParam *pAxisParam);
- WMX3APIFUNC Import(wchar_t *pPath, SystemParam *pParam, AxisParam *pAxisParam);
- WMX3APIFUNC Import(char *pPath, SystemParam *pParam, int axis, AxisSelection *copyParamToAxes = NULL);
- WMX3APIFUNC Import(wchar_t *pPath, SystemParam *pParam, int axis, AxisSelection *copyParamToAxes = NULL);
- WMX3APIFUNC Import(char *pPath, AxisParam *pAxisParam, int axis, AxisSelection *copyParamToAxes = NULL);
- WMX3APIFUNC Import(wchar_t *pPath, AxisParam *pAxisParam, int axis, AxisSelection *copyParamToAxes = NULL);
- WMX3APIFUNC Import(char *pPath, SystemParam *pParam, AxisParam *pAxisParam, int axis, AxisSelection *copyParamToAxes = NULL);
- WMX3APIFUNC Import(wchar_t *pPath, SystemParam *pParam, AxisParam *pAxisParam, int axis, AxisSelection *copyParamToAxes = NULL);

## Signatures

```cpp
WMX3APIFUNC Import ( char * pPath , SystemParam * pParam )
```

```cpp
WMX3APIFUNC Import ( wchar_t * pPath , SystemParam * pParam )
```

```cpp
WMX3APIFUNC Import ( char * pPath , AxisParam * pAxisParam )
```

```cpp
WMX3APIFUNC Import ( wchar_t * pPath , AxisParam * pAxisParam )
```

```cpp
WMX3APIFUNC Import ( char * pPath , SystemParam * pParam , AxisParam * pAxisParam )
```

```cpp
WMX3APIFUNC Import ( wchar_t * pPath , SystemParam * pParam , AxisParam * pAxisParam )
```

```cpp
WMX3APIFUNC Import ( char * pPath , SystemParam * pParam , int axis , AxisSelection * copyParamToAxes = NULL )
```

```cpp
WMX3APIFUNC Import ( wchar_t * pPath , SystemParam * pParam , int axis , AxisSelection * copyParamToAxes = NULL )
```

```cpp
WMX3APIFUNC Import ( char * pPath , AxisParam * pAxisParam , int axis , AxisSelection * copyParamToAxes = NULL )
```

```cpp
WMX3APIFUNC Import ( wchar_t * pPath , AxisParam * pAxisParam , int axis , AxisSelection * copyParamToAxes = NULL )
```

```cpp
WMX3APIFUNC Import ( char * pPath , SystemParam * pParam , AxisParam * pAxisParam , int axis , AxisSelection * copyParamToAxes = NULL )
```

```cpp
WMX3APIFUNC Import ( wchar_t * pPath , SystemParam * pParam , AxisParam * pAxisParam , int axis , AxisSelection * copyParamToAxes = NULL )
```

## Overload 1

```cpp
WMX3APIFUNC Import ( char * pPath , AxisParam * pAxisParam )
```

Source: classwmx3_api_1_1_config.html#a08703cd020bc519279e535451f3e63a3

Import parameters from an xml file.

Parameters [in] pPath The absolute file path to load the parameter file from. [out] pAxisParam A pointer to an object of the AxisParam class that will contain the parameters that are loaded.

Remarks

This function reads parameter settings from an xml file and copies them to the parameters class passed to this function. Parameter settings that are not in the file are not overwritten.

See also Parameters - Overview

## Overload 2

```cpp
WMX3APIFUNC Import ( char * pPath , AxisParam * pAxisParam , int axis , AxisSelection * copyParamToAxes = NULL )
```

Source: classwmx3_api_1_1_config.html#a7e1808a08b7bfed63aca46b490504a42

Import axis parameters of one axis from an xml file.

Parameters [in] pPath The absolute file path to load the parameter file from. [out] pAxisParam A pointer to an object of the AxisParam class that will contain the parameters that are loaded. Although this class contains parameter settings
for all axes, only the parameter values corresponding to the specified axis or axes will be modified by this function. [in] axis The axis to import the parameter settings. [in] copyParamToAxes An optional parameter that specifies a set to
axes to copy the imported parameter settings to. The parameter settings imported for the specified axis will also be copied to the variables in pAxisParam corresponding to the set of axes specified in copyParamToAxes. This can be used to
apply the same set of parameters to multiple axes.

Remarks

This function reads parameter settings from an xml file and copies them to the parameters class passed to this function. Parameter settings that are not in the file are not overwritten.

The parameter settings of only one axis is read from file, even if the file contains parameter settings for other axes.

See also Parameters - Overview

## Overload 3

```cpp
WMX3APIFUNC Import ( char * pPath , SystemParam * pParam )
```

Source: classwmx3_api_1_1_config.html#a4d5b1fd20d9771822ec5f2fb96b8db83

Import system parameters from an xml file.

Parameters [in] pPath The absolute file path to load the parameter file from. [out] pParam A pointer to an object of the SystemParam class that will contain the parameters that are loaded.

Remarks

This function reads parameter settings from an xml file and copies them to the parameters class passed to this function. Parameter settings that are not in the file are not overwritten.

See also Parameters - Overview

## Overload 4

```cpp
WMX3APIFUNC Import ( char * pPath , SystemParam * pParam , AxisParam * pAxisParam )
```

Source: classwmx3_api_1_1_config.html#a3c0024c9e34225e8d78d2f0b356e310e

Import parameters from an xml file.

Parameters [in] pPath The absolute file path to load the parameter file from. [out] pParam A pointer to an object of the SystemParam class that will contain the parameters that are loaded. [out] pAxisParam A pointer to an object of the
AxisParam class that will contain the parameters that are loaded.

Remarks

This function reads parameter settings from an xml file and copies them to the parameters class passed to this function. Parameter settings that are not in the file are not overwritten.

See also Parameters - Overview

## Overload 5

```cpp
WMX3APIFUNC Import ( char * pPath , SystemParam * pParam , AxisParam * pAxisParam , int axis , AxisSelection * copyParamToAxes = NULL )
```

Source: classwmx3_api_1_1_config.html#a007633864261ca2fa8e7e3e313c9c703

Import system and axis parameters of one axis from an xml file.

Parameters [in] pPath The absolute file path to load the parameter file from. [out] pParam A pointer to an object of the SystemParam class that will contain the parameters that are loaded. Although this class contains parameter settings for
all axes, only the parameter values corresponding to the specified axis or axes will be modified by this function. [out] pAxisParam A pointer to an object of the AxisParam class that will contain the parameters that are loaded. Although
this class contains parameter settings for all axes, only the parameter values corresponding to the specified axis or axes will be modified by this function. [in] axis The axis to import the parameter settings. [in] copyParamToAxes An
optional parameter that specifies a set to axes to copy the imported parameter settings to. The parameter settings imported for the specified axis will also be copied to the variables in pParam and pAxisParam corresponding to the set of
axes specified in copyParamToAxes. This can be used to apply the same set of parameters to multiple axes.

Remarks

This function reads parameter settings from an xml file and copies them to the parameters class passed to this function. Parameter settings that are not in the file are not overwritten.

The parameter settings of only one axis is read from file, even if the file contains parameter settings for other axes.

This function will not import parameters that are common to all axes, such as enableFlightRecorder and enableEStopSignal . It will import axis-specific parameters in the FlightRecorderParam and EmergencyStopParam classes such as
collectAxisFlightRecorderData and eStopDec .

See also Parameters - Overview

## Overload 6

```cpp
WMX3APIFUNC Import ( char * pPath , SystemParam * pParam , int axis , AxisSelection * copyParamToAxes = NULL )
```

Source: classwmx3_api_1_1_config.html#a2d8f0800580cd4231201f3e5cdf78e49

Import system parameters of one axis from an xml file.

Parameters [in] pPath The absolute file path to load the parameter file from. [out] pParam A pointer to an object of the SystemParam class that will contain the parameters that are loaded. Although this class contains parameter settings for
all axes, only the parameter values corresponding to the specified axis or axes will be modified by this function. [in] axis The axis to import the parameter settings. [in] copyParamToAxes An optional parameter that specifies a set to axes
to copy the imported parameter settings to. The parameter settings imported for the specified axis will also be copied to the variables in pParam corresponding to the set of axes specified in copyParamToAxes. This can be used to apply the
same set of parameters to multiple axes.

Remarks

This function reads parameter settings from an xml file and copies them to the parameters class passed to this function. Parameter settings that are not in the file are not overwritten.

The parameter settings of only one axis is read from file, even if the file contains parameter settings for other axes.

This function will not import parameters that are common to all axes, such as enableFlightRecorder and enableEStopSignal . It will import axis-specific parameters in the FlightRecorderParam and EmergencyStopParam classes such as
collectAxisFlightRecorderData and eStopDec .

See also Parameters - Overview

## Overload 7

```cpp
WMX3APIFUNC Import ( wchar_t * pPath , AxisParam * pAxisParam )
```

Source: classwmx3_api_1_1_config.html#af778c678d40985e5065fed0bdd52e4a2

Import parameters from an xml file.

Parameters [in] pPath The absolute file path to load the parameter file from. [out] pAxisParam A pointer to an object of the AxisParam class that will contain the parameters that are loaded.

Remarks

This function is a variation of Import that accepts a wchar_t array for the file path string. Use this function when using Unicode character sets.

The imported file itself is read using the same character set as Import . A file that is compatible with either version of this function is also compatible with the other.

See also Parameters - Overview

## Overload 8

```cpp
WMX3APIFUNC Import ( wchar_t * pPath , AxisParam * pAxisParam , int axis , AxisSelection * copyParamToAxes = NULL )
```

Source: classwmx3_api_1_1_config.html#a4aa821841c1759335926bfd365f59aa5

Import axis parameters of one axis from an xml file.

Parameters [in] pPath The absolute file path to load the parameter file from. [out] pAxisParam A pointer to an object of the AxisParam class that will contain the parameters that are loaded. Although this class contains parameter settings
for all axes, only the parameter values corresponding to the specified axis or axes will be modified by this function. [in] axis The axis to import the parameter settings. [in] copyParamToAxes An optional parameter that specifies a set to
axes to copy the imported parameter settings to. The parameter settings imported for the specified axis will also be copied to the variables in pAxisParam corresponding to the set of axes specified in copyParamToAxes. This can be used to
apply the same set of parameters to multiple axes.

Remarks

This function is a variation of Import that accepts a wchar_t array for the file path string. Use this function when using Unicode character sets.

The imported file itself is read using the same character set as Import . A file that is compatible with either version of this function is also compatible with the other.

See also Parameters - Overview

## Overload 9

```cpp
WMX3APIFUNC Import ( wchar_t * pPath , SystemParam * pParam )
```

Source: classwmx3_api_1_1_config.html#a5ee156c8f21ec46008a201613f1d54a1

Import system parameters from an xml file.

Parameters [in] pPath The absolute file path to load the parameter file from. [out] pParam A pointer to an object of the SystemParam class that will contain the parameters that are loaded.

Remarks

This function is a variation of Import that accepts a wchar_t array for the file path string. Use this function when using Unicode character sets.

The imported file itself is read using the same character set as Import . A file that is compatible with either version of this function is also compatible with the other.

See also Parameters - Overview

## Overload 10

```cpp
WMX3APIFUNC Import ( wchar_t * pPath , SystemParam * pParam , AxisParam * pAxisParam )
```

Source: classwmx3_api_1_1_config.html#a550650390e68e30983298ec1a3ff16a2

Import parameters from an xml file.

Parameters [in] pPath The absolute file path to load the parameter file from. [out] pParam A pointer to an object of the SystemParam class that will contain the parameters that are loaded. [out] pAxisParam A pointer to an object of the
AxisParam class that will contain the parameters that are loaded.

Remarks

This function is a variation of Import that accepts a wchar_t array for the file path string. Use this function when using Unicode character sets.

The imported file itself is read using the same character set as Import . A file that is compatible with either version of this function is also compatible with the other.

See also Parameters - Overview

## Overload 11

```cpp
WMX3APIFUNC Import ( wchar_t * pPath , SystemParam * pParam , AxisParam * pAxisParam , int axis , AxisSelection * copyParamToAxes = NULL )
```

Source: classwmx3_api_1_1_config.html#a91c152965640ca57d8b2eef3e40b09c6

Import system and axis parameters of one axis from an xml file.

Parameters [in] pPath The absolute file path to load the parameter file from. [out] pParam A pointer to an object of the SystemParam class that will contain the parameters that are loaded. Although this class contains parameter settings for
all axes, only the parameter values corresponding to the specified axis or axes will be modified by this function. [out] pAxisParam A pointer to an object of the AxisParam class that will contain the parameters that are loaded. Although
this class contains parameter settings for all axes, only the parameter values corresponding to the specified axis or axes will be modified by this function. [in] axis The axis to import the parameter settings. [in] copyParamToAxes An
optional parameter that specifies a set to axes to copy the imported parameter settings to. The parameter settings imported for the specified axis will also be copied to the variables in pParam and pAxisParam corresponding to the set of
axes specified in copyParamToAxes. This can be used to apply the same set of parameters to multiple axes.

Remarks

This function is a variation of Import that accepts a wchar_t array for the file path string. Use this function when using Unicode character sets.

The imported file itself is read using the same character set as Import . A file that is compatible with either version of this function is also compatible with the other.

See also Parameters - Overview

## Overload 12

```cpp
WMX3APIFUNC Import ( wchar_t * pPath , SystemParam * pParam , int axis , AxisSelection * copyParamToAxes = NULL )
```

Source: classwmx3_api_1_1_config.html#a3e0cd4be9913ed6ef2afa5f0ad10d8a2

Import system parameters of one axis from an xml file.

Parameters [in] pPath The absolute file path to load the parameter file from. [out] pParam A pointer to an object of the SystemParam class that will contain the parameters that are loaded. Although this class contains parameter settings for
all axes, only the parameter values corresponding to the specified axis or axes will be modified by this function. [in] axis The axis to import the parameter settings. [in] copyParamToAxes An optional parameter that specifies a set to axes
to copy the imported parameter settings to. The parameter settings imported for the specified axis will also be copied to the variables in pParam corresponding to the set of axes specified in copyParamToAxes. This can be used to apply the
same set of parameters to multiple axes.

Remarks

This function is a variation of Import that accepts a wchar_t array for the file path string. Use this function when using Unicode character sets.

The imported file itself is read using the same character set as Import . A file that is compatible with either version of this function is also compatible with the other.

See also Parameters - Overview
