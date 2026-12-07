# wmx3Api::IO::GetOutAnalogDataInt

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::GetOutAnalogDataInt
- GetOutAnalogDataInt
- WMX3APIFUNC GetOutAnalogDataInt(int addr, int *pAnalogData);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC GetOutAnalogDataInt ( int addr , int * pAnalogData )
```

## Documentation

```cpp
WMX3APIFUNC GetOutAnalogDataInt ( int addr , int * pAnalogData )
```

Source: classwmx3_api_1_1_io.html#a652b82c7e5e86bdcda48656ec0d1f127

Get the value of output analog data spanning four bytes.

Parameters [in] addr The byte address of the first byte of the analog data. [out] pAnalogData A pointer to a char that will receive the data.

Remarks

This function reads four bytes of the output address space and returns the data as an int type analog data value.

If the address of the data read by this function crosses the boundary of a multiple of 64 (addr is 61-63, 125-127, 189-191, 253-255, etc.), the data is not read atomically. In this case, if the data is overwritten by another thread at the
same time, partially updated data may be read.

It is recommended to use GetOutAnalogDataIntEx for faster response.

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
