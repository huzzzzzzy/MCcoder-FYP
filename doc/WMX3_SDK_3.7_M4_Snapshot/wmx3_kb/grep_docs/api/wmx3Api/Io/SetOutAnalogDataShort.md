# wmx3Api::IO::SetOutAnalogDataShort

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::SetOutAnalogDataShort
- SetOutAnalogDataShort
- WMX3APIFUNC SetOutAnalogDataShort(int addr, short analogData);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC SetOutAnalogDataShort ( int addr , short analogData )
```

## Documentation

```cpp
WMX3APIFUNC SetOutAnalogDataShort ( int addr , short analogData )
```

Source: classwmx3_api_1_1_io.html#a7afd765bc1b2c2d5882d96bd9e1abcd4

Set the value of output analog data spanning two bytes.

Parameters [in] addr The byte address of the first byte of the analog data. [in] analogData The value of the analog data to set the output bytes to.

Remarks

This function sets two bytes of the output address space to the specified short type analog data value.

If the address of the data set by this function crosses the boundary of a multiple of 64 (addr is 63, 127, 191, 255, etc.), the data is not set atomically. In this case, if the data is read by another thread at the same time, partially
updated data may be read.

It is recommended to use SetOutAnalogDataShortEx for faster response.

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
