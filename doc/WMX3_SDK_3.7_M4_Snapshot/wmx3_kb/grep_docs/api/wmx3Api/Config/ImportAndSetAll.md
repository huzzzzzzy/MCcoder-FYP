# wmx3Api::Config::ImportAndSetAll

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::ImportAndSetAll
- ImportAndSetAll
- wmx3Api::Config
- WMX3APIFUNC ImportAndSetAll(char *pPath, SystemParam *pParamError = NULL, AxisParam *pAxisParamError = NULL);
- Config
- WMX3APIFUNC ImportAndSetAll(wchar_t *pPath, SystemParam *pParamError = NULL, AxisParam *pAxisParamError = NULL);

## Signatures

```cpp
WMX3APIFUNC ImportAndSetAll ( char * pPath , SystemParam * pParamError = NULL , AxisParam * pAxisParamError = NULL )
```

```cpp
WMX3APIFUNC ImportAndSetAll ( wchar_t * pPath , SystemParam * pParamError = NULL , AxisParam * pAxisParamError = NULL )
```

## Overload 1

```cpp
WMX3APIFUNC ImportAndSetAll ( char * pPath , SystemParam * pParamError = NULL , AxisParam * pAxisParamError = NULL )
```

Source: classwmx3_api_1_1_config.html#a1f4e1c03223b0a0068204c6eeaf1c318

Imports parameters from an xml file and set them as the current parameters for all axes.

Parameters [in] pPath The absolute file path to load the parameter file from. [in] pParamError An optional argument that returns which parameters were invalid. Each value inside the SystemParam object that is passed to this argument will
contain 0 if that parameter was valid and 1 if that parameter was invalid. [in] pAxisParamError An optional argument that returns which parameters were invalid. Each value inside the AxisParam object that is passed to this argument will
contain 0 if that parameter was valid and 1 if that parameter was invalid.

Remarks

This function imports parameter settings from the specified xml file, and then sets the imported parameters as the current parameter settings. If any parameter settings are not defined in the xml file, they will be set to 0, which often is
an invalid setting and causes the API to return ParameterSettingsInvalid .

See also Parameters - Overview

## Overload 2

```cpp
WMX3APIFUNC ImportAndSetAll ( wchar_t * pPath , SystemParam * pParamError = NULL , AxisParam * pAxisParamError = NULL )
```

Source: classwmx3_api_1_1_config.html#a524eb76860011339aa0f1a7e7cb6fe51

Imports parameters from an xml file and set them as the current parameters for all axes.

Parameters [in] pPath The absolute file path to load the parameter file from. [in] pParamError An optional argument that returns which parameters were invalid. Each value inside the SystemParam object that is passed to this argument will
contain 0 if that parameter was valid and 1 if that parameter was invalid. [in] pAxisParamError An optional argument that returns which parameters were invalid. Each value inside the AxisParam object that is passed to this argument will
contain 0 if that parameter was valid and 1 if that parameter was invalid.

Remarks

This function is a variation of ImportAndSetAll that accepts a wchar_t array for the file path string. Use this function when using Unicode character sets.

The imported file itself is read using the same character set as ImportAndSetAll . A file that is compatible with either version of this function is also compatible with the other.

See also Parameters - Overview
