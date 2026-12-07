# wmx3Api::IO::SetOutAnalogDataUChar

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment
Reference scope: project SDK 3.7


Kind: method family
Owner: wmx3Api::IO

Aliases:
- wmx3Api::IO::SetOutAnalogDataUChar
- SetOutAnalogDataUChar
- WMX3APIFUNC SetOutAnalogDataUChar(int addr, unsigned char analogData);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC SetOutAnalogDataUChar ( int addr , unsigned char analogData )
```

## Documentation

```cpp
WMX3APIFUNC SetOutAnalogDataUChar ( int addr , unsigned char analogData )
```

Source: classwmx3_api_1_1_io.html#a6254ae2788c13d74f5b3b3dafd03a462

Set the value of output analog data spanning one byte.

Parameters [in] addr The byte address of the first byte of the analog data. [in] analogData The value of the analog data to set the output bytes to.

Remarks

This function sets one byte of the output address space to the specified unsigned char type analog data value.

It is recommended to use SetOutAnalogDataUCharEx for faster response.

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
