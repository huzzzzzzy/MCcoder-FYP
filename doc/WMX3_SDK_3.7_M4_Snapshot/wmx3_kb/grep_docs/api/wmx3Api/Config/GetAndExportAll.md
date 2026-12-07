# wmx3Api::Config::GetAndExportAll

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::GetAndExportAll
- GetAndExportAll
- wmx3Api::Config
- WMX3APIFUNC GetAndExportAll(char *pPath);
- Config
- WMX3APIFUNC GetAndExportAll(wchar_t *pPath);

## Signatures

```cpp
WMX3APIFUNC GetAndExportAll ( char * pPath )
```

```cpp
WMX3APIFUNC GetAndExportAll ( wchar_t * pPath )
```

## Overload 1

```cpp
WMX3APIFUNC GetAndExportAll ( char * pPath )
```

Source: classwmx3_api_1_1_config.html#a426ef4caec0179993a304cf01a380d99

Get the current parameters for all axes and export them to an xml file.

Parameters [in] pPath The absolute file path to save the parameter file to.

Remarks

This function gets the current system parameter settings and axis parameter settings for all axes, and then exports them to an xml file.

See also Parameters - Overview

## Overload 2

```cpp
WMX3APIFUNC GetAndExportAll ( wchar_t * pPath )
```

Source: classwmx3_api_1_1_config.html#ac02caa0b3b5fdacd91f2deb033100102

Get the current parameters for all axes and export them to an xml file.

Parameters [in] pPath The absolute file path to save the parameter file to.

Remarks

This function is a variation of GetAndExportAll that accepts a wchar_t array for the file path string. Use this function when using Unicode character sets.

The exported file itself uses the same character set as GetAndExportAll . Files created with either version of this function are identical.

See also Parameters - Overview
