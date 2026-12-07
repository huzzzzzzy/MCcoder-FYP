# wmx3Api::IO::SetOutAnalogDataChar

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::SetOutAnalogDataChar
- SetOutAnalogDataChar
- WMX3APIFUNC SetOutAnalogDataChar(int addr, char analogData);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC SetOutAnalogDataChar ( int addr , char analogData )
```

## Documentation

```cpp
WMX3APIFUNC SetOutAnalogDataChar ( int addr , char analogData )
```

Source: classwmx3_api_1_1_io.html#acad9517ae568ebf064debe4e3cba88d0

Set the value of output analog data spanning one byte.

Parameters [in] addr The byte address of the first byte of the analog data. [in] analogData The value of the analog data to set the output bytes to.

Remarks

This function sets one byte of the output address space to the specified char type analog data value.

It is recommended to use SetOutAnalogDataCharEx for faster response.

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
