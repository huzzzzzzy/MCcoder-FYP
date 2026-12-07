# wmx3Api::IO::GetInAnalogDataUChar

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::GetInAnalogDataUChar
- GetInAnalogDataUChar
- WMX3APIFUNC GetInAnalogDataUChar(int addr, unsigned char *pAnalogData);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC GetInAnalogDataUChar ( int addr , unsigned char * pAnalogData )
```

## Documentation

```cpp
WMX3APIFUNC GetInAnalogDataUChar ( int addr , unsigned char * pAnalogData )
```

Source: classwmx3_api_1_1_io.html#a1d416d4228449e04989ada8160c3617b

Get the value of input analog data spanning one byte.

Parameters [in] addr The byte address of the first byte of the analog data. [out] pAnalogData A pointer to an unsigned char that will receive the data.

Remarks

This function reads one byte of the input address space and returns the data as an unsigned char type analog data value.

This function obtains the input data that was read by the engine during the most recent interrupt (communication cycle).

It is recommended to use GetInAnalogDataUCharEx for faster response.

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
