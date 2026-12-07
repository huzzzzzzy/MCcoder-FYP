# wmx3Api::IO::GetInAnalogDataShort

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::GetInAnalogDataShort
- GetInAnalogDataShort
- WMX3APIFUNC GetInAnalogDataShort(int addr, short *pAnalogData);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC GetInAnalogDataShort ( int addr , short * pAnalogData )
```

## Documentation

```cpp
WMX3APIFUNC GetInAnalogDataShort ( int addr , short * pAnalogData )
```

Source: classwmx3_api_1_1_io.html#ab28b4757ff9b67eb6f066de00836b802

Get the value of input analog data spanning two bytes.

Parameters [in] addr The byte address of the first byte of the analog data. [out] pAnalogData A pointer to a short that will receive the data.

Remarks

This function reads two bytes of the input address space and returns the data as a short type analog data value.

This function obtains the input data that was read by the engine during the most recent interrupt (communication cycle).

If the address of the data read by this function crosses the boundary of a multiple of 64 (addr is 63, 127, 191, 255, etc.), the data is not read atomically. In this case, if the data is overwritten by another thread at the same time (for
example, if a communication interrupt occurs), partially updated data may be read.

It is recommended to use GetInAnalogDataShortEx for faster response.

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
