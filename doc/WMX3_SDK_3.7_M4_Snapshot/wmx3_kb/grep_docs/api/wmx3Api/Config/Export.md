# wmx3Api::Config::Export

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::Export
- Export
- wmx3Api::Config
- WMX3APIFUNC Export(char *pPath, SystemParam *pParam);
- Config
- WMX3APIFUNC Export(wchar_t *pPath, SystemParam *pParam);
- WMX3APIFUNC Export(char *pPath, AxisParam *pAxisParam);
- WMX3APIFUNC Export(wchar_t *pPath, AxisParam *pAxisParam);
- WMX3APIFUNC Export(char *pPath, SystemParam *pParam, AxisParam *pAxisParam);
- WMX3APIFUNC Export(wchar_t *pPath, SystemParam *pParam, AxisParam *pAxisParam);
- WMX3APIFUNC Export(char *pPath, SystemParam *pParam, int axis);
- WMX3APIFUNC Export(wchar_t *pPath, SystemParam *pParam, int axis);
- WMX3APIFUNC Export(char *pPath, AxisParam *pAxisParam, int axis);
- WMX3APIFUNC Export(wchar_t *pPath, AxisParam *pAxisParam, int axis);
- WMX3APIFUNC Export(char *pPath, SystemParam *pParam, AxisParam *pAxisParam, int axis);
- WMX3APIFUNC Export(wchar_t *pPath, SystemParam *pParam, AxisParam *pAxisParam, int axis);

## Signatures

```cpp
WMX3APIFUNC Export ( char * pPath , SystemParam * pParam )
```

```cpp
WMX3APIFUNC Export ( wchar_t * pPath , SystemParam * pParam )
```

```cpp
WMX3APIFUNC Export ( char * pPath , AxisParam * pAxisParam )
```

```cpp
WMX3APIFUNC Export ( wchar_t * pPath , AxisParam * pAxisParam )
```

```cpp
WMX3APIFUNC Export ( char * pPath , SystemParam * pParam , AxisParam * pAxisParam )
```

```cpp
WMX3APIFUNC Export ( wchar_t * pPath , SystemParam * pParam , AxisParam * pAxisParam )
```

```cpp
WMX3APIFUNC Export ( char * pPath , SystemParam * pParam , int axis )
```

```cpp
WMX3APIFUNC Export ( wchar_t * pPath , SystemParam * pParam , int axis )
```

```cpp
WMX3APIFUNC Export ( char * pPath , AxisParam * pAxisParam , int axis )
```

```cpp
WMX3APIFUNC Export ( wchar_t * pPath , AxisParam * pAxisParam , int axis )
```

```cpp
WMX3APIFUNC Export ( char * pPath , SystemParam * pParam , AxisParam * pAxisParam , int axis )
```

```cpp
WMX3APIFUNC Export ( wchar_t * pPath , SystemParam * pParam , AxisParam * pAxisParam , int axis )
```

## Overload 1

```cpp
WMX3APIFUNC Export ( char * pPath , AxisParam * pAxisParam )
```

Source: classwmx3_api_1_1_config.html#a389ef1eaf8c6ccc1e4160141dda0f35b

Export axis parameters to an xml file.

Parameters [in] pPath The absolute file path to save the parameter file to. [in] pAxisParam A pointer to an object of the AxisParam class that contains the parameters to be exported.

Remarks

This function writes the parameter settings passed to this function to an xml file. The parameter settings can be read from the xml file using one of the Import functions.

See also Parameters - Overview

## Overload 2

```cpp
WMX3APIFUNC Export ( char * pPath , AxisParam * pAxisParam , int axis )
```

Source: classwmx3_api_1_1_config.html#a70cd7eca7cc7c4e9f7d75fa20e937e49

Export axis parameters of one axis to an xml file.

Parameters [in] pPath The absolute file path to save the parameter file to. [in] pAxisParam A pointer to an object of the AxisParam class that contains the parameters to be exported. Although this class contains parameter settings for all
axes, only the parameter settings for the specified axis will be exported. [in] axis The axis to export the parameter settings.

Remarks

This function writes the parameter settings passed to this function to an xml file. The parameter settings can be read from the xml file using one of the Import functions.

The parameter settings of only one axis is written to file.

See also Parameters - Overview

## Overload 3

```cpp
WMX3APIFUNC Export ( char * pPath , SystemParam * pParam )
```

Source: classwmx3_api_1_1_config.html#ae7f7af4226525b5df898187e06b62c7d

Export system parameters to an xml file.

Parameters [in] pPath The absolute file path to save the parameter file to. [in] pParam A pointer to an object of the SystemParam class that contains the parameters to be exported.

Remarks

This function writes the parameter settings passed to this function to an xml file. The parameter settings can be read from the xml file using one of the Import functions.

See also Parameters - Overview

## Overload 4

```cpp
WMX3APIFUNC Export ( char * pPath , SystemParam * pParam , AxisParam * pAxisParam )
```

Source: classwmx3_api_1_1_config.html#ae50a26a943a8eed10b10d59490ed4ab6

Export system and axis parameters to an xml file.

Parameters [in] pPath The absolute file path to save the parameter file to. [in] pParam A pointer to an object of the SystemParam class that contains the parameters to be exported. [in] pAxisParam A pointer to an object of the AxisParam
class that contains the parameters to be exported.

Remarks

This function writes the parameter settings passed to this function to an xml file. The parameter settings can be read from the xml file using one of the Import functions.

See also Parameters - Overview

## Overload 5

```cpp
WMX3APIFUNC Export ( char * pPath , SystemParam * pParam , AxisParam * pAxisParam , int axis )
```

Source: classwmx3_api_1_1_config.html#afd447e0f912de01b67d69d7992661369

Export system and axis parameters of one axis to an xml file.

Parameters [in] pPath The absolute file path to save the parameter file to. [in] pParam A pointer to an object of the SystemParam class that contains the parameters to be exported. Although this class contains parameter settings for all
axes, only the parameter settings for the specified axis will be exported. [in] pAxisParam A pointer to an object of the AxisParam class that contains the parameters to be exported. Although this class contains parameter settings for all
axes, only the parameter settings for the specified axis will be exported. [in] axis The axis to export the parameter settings.

Remarks

This function writes the parameter settings passed to this function to an xml file. The parameter settings can be read from the xml file using one of the Import functions.

The parameter settings of only one axis is written to file.

This function will not export parameters that are common to all axes, such as enableFlightRecorder and enableEStopSignal . It will export axis-specific parameters in the FlightRecorderParam and EmergencyStopParam classes such as
collectAxisFlightRecorderData and eStopDec .

See also Parameters - Overview

## Overload 6

```cpp
WMX3APIFUNC Export ( char * pPath , SystemParam * pParam , int axis )
```

Source: classwmx3_api_1_1_config.html#a4d30203ccedfc4981e10b36eb203bd7f

Export system parameters of one axis to an xml file.

Parameters [in] pPath The absolute file path to save the parameter file to. [in] pParam A pointer to an object of the SystemParam class that contains the parameters to be exported. Although this class contains parameter settings for all
axes, only the parameter settings for the specified axis will be exported. [in] axis The axis to export the parameter settings.

Remarks

This function writes the parameter settings passed to this function to an xml file. The parameter settings can be read from the xml file using one of the Import functions.

The parameter settings of only one axis is written to file.

This function will not export parameters that are common to all axes, such as enableFlightRecorder and enableEStopSignal . It will export axis-specific parameters in the FlightRecorderParam and EmergencyStopParam classes such as
collectAxisFlightRecorderData and eStopDec .

See also Parameters - Overview

## Overload 7

```cpp
WMX3APIFUNC Export ( wchar_t * pPath , AxisParam * pAxisParam )
```

Source: classwmx3_api_1_1_config.html#a738fff3c274fe82b6d29b6f42f12c6a8

Export axis parameters to an xml file.

Parameters [in] pPath The absolute file path to save the parameter file to. [in] pAxisParam A pointer to an object of the AxisParam class that contains the parameters to be exported.

Remarks

This function is a variation of Export that accepts a wchar_t array for the file path string. Use this function when using Unicode character sets.

The exported file itself uses the same character set as Export . Files created with either version of this function are identical.

See also Parameters - Overview

## Overload 8

```cpp
WMX3APIFUNC Export ( wchar_t * pPath , AxisParam * pAxisParam , int axis )
```

Source: classwmx3_api_1_1_config.html#a734ef3d728319cdb5aa35d6d0743d750

Export axis parameters of one axis to an xml file.

Parameters [in] pPath The absolute file path to save the parameter file to. [in] pAxisParam A pointer to an object of the AxisParam class that contains the parameters to be exported. Although this class contains parameter settings for all
axes, only the parameter settings for the specified axis will be exported. [in] axis The axis to export the parameter settings.

Remarks

This function is a variation of Export that accepts a wchar_t array for the file path string. Use this function when using Unicode character sets.

The exported file itself uses the same character set as Export . Files created with either version of this function are identical.

See also Parameters - Overview

## Overload 9

```cpp
WMX3APIFUNC Export ( wchar_t * pPath , SystemParam * pParam )
```

Source: classwmx3_api_1_1_config.html#ad94f5b9d55f613116f0d0bc3f40812b1

Export system parameters to an xml file.

Parameters [in] pPath The absolute file path to save the parameter file to. [in] pParam A pointer to an object of the SystemParam class that contains the parameters to be exported.

Remarks

This function is a variation of Export that accepts a wchar_t array for the file path string. Use this function when using Unicode character sets.

The exported file itself uses the same character set as Export . Files created with either version of this function are identical.

See also Parameters - Overview

## Overload 10

```cpp
WMX3APIFUNC Export ( wchar_t * pPath , SystemParam * pParam , AxisParam * pAxisParam )
```

Source: classwmx3_api_1_1_config.html#a0edebc274fdbb7fc44044e75c66df980

Export system and axis parameters to an xml file.

Parameters [in] pPath The absolute file path to save the parameter file to. [in] pParam A pointer to an object of the SystemParam class that contains the parameters to be exported. [in] pAxisParam A pointer to an object of the AxisParam
class that contains the parameters to be exported.

Remarks

This function is a variation of Export that accepts a wchar_t array for the file path string. Use this function when using Unicode character sets.

The exported file itself uses the same character set as Export . Files created with either version of this function are identical.

See also Parameters - Overview

## Overload 11

```cpp
WMX3APIFUNC Export ( wchar_t * pPath , SystemParam * pParam , AxisParam * pAxisParam , int axis )
```

Source: classwmx3_api_1_1_config.html#a0d01a3740f70915aaa7f56e27b28a1f8

Export system and axis parameters of one axis to an xml file.

Parameters [in] pPath The absolute file path to save the parameter file to. [in] pParam A pointer to an object of the SystemParam class that contains the parameters to be exported. Although this class contains parameter settings for all
axes, only the parameter settings for the specified axis will be exported. [in] pAxisParam A pointer to an object of the AxisParam class that contains the parameters to be exported. Although this class contains parameter settings for all
axes, only the parameter settings for the specified axis will be exported. [in] axis The axis to export the parameter settings.

Remarks

This function is a variation of Export that accepts a wchar_t array for the file path string. Use this function when using Unicode character sets.

The exported file itself uses the same character set as Export . Files created with either version of this function are identical.

See also Parameters - Overview

## Overload 12

```cpp
WMX3APIFUNC Export ( wchar_t * pPath , SystemParam * pParam , int axis )
```

Source: classwmx3_api_1_1_config.html#aaa01d8c0ccd11586e0ae11c7aa48f6e9

Export system parameters of one axis to an xml file.

Parameters [in] pPath The absolute file path to save the parameter file to. [in] pParam A pointer to an object of the SystemParam class that contains the parameters to be exported. Although this class contains parameter settings for all
axes, only the parameter settings for the specified axis will be exported. [in] axis The axis to export the parameter settings.

Remarks

This function is a variation of Export that accepts a wchar_t array for the file path string. Use this function when using Unicode character sets.

The exported file itself uses the same character set as Export . Files created with either version of this function are identical.

See also Parameters - Overview
