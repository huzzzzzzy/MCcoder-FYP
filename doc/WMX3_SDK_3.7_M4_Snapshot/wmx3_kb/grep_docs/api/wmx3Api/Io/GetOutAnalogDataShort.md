# wmx3Api::IO::GetOutAnalogDataShort

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::GetOutAnalogDataShort
- GetOutAnalogDataShort
- WMX3APIFUNC GetOutAnalogDataShort(int addr, short *pAnalogData);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC GetOutAnalogDataShort ( int addr , short * pAnalogData )
```

## Documentation

```cpp
WMX3APIFUNC GetOutAnalogDataShort ( int addr , short * pAnalogData )
```

Source: classwmx3_api_1_1_io.html#a53ec2aaf054f6a45852eeaa0a68606b5

Get the value of output analog data spanning two bytes.

Parameters [in] addr The byte address of the first byte of the analog data. [out] pAnalogData A pointer to a char that will receive the data.

Remarks

This function reads two bytes of the output address space and returns the data as a short type analog data value.

If the address of the data read by this function crosses the boundary of a multiple of 64 (addr is 63, 127, 191, 255, etc.), the data is not read atomically. In this case, if the data is overwritten by another thread at the same time,
partially updated data may be read.

It is recommended to use GetOutAnalogDataShortEx for faster response.

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
