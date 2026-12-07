# wmx3Api::IO::GetOutAnalogDataChar

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::GetOutAnalogDataChar
- GetOutAnalogDataChar
- WMX3APIFUNC GetOutAnalogDataChar(int addr, char *pAnalogData);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC GetOutAnalogDataChar ( int addr , char * pAnalogData )
```

## Documentation

```cpp
WMX3APIFUNC GetOutAnalogDataChar ( int addr , char * pAnalogData )
```

Source: classwmx3_api_1_1_io.html#af23544499f02e7c52ac3681f37c539a8

Get the value of output analog data spanning one byte.

Parameters [in] addr The byte address of the first byte of the analog data. [out] pAnalogData A pointer to a char that will receive the data.

Remarks

This function reads one byte of the output address space and returns the data as a char type analog data value.

It is recommended to use GetOutAnalogDataCharEx for faster response.

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
