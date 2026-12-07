# wmx3Api::IO::SetOutAnalogDataUShortEx

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment
Reference scope: project SDK 3.7


Kind: method family
Owner: wmx3Api::IO

Aliases:
- wmx3Api::IO::SetOutAnalogDataUShortEx
- SetOutAnalogDataUShortEx
- WMX3APIFUNC SetOutAnalogDataUShortEx(int addr, unsigned short analogData);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC SetOutAnalogDataUShortEx ( int addr , unsigned short analogData )
```

## Documentation

```cpp
WMX3APIFUNC SetOutAnalogDataUShortEx ( int addr , unsigned short analogData )
```

Source: classwmx3_api_1_1_io.html#a8d0bd19b6efc81751c01251b295064bf

Set the value of output analog data spanning two bytes.

Parameters [in] addr The byte address of the first byte of the analog data. [in] analogData The value of the analog data to set the output bytes to.

Remarks

This function sets two bytes of the output address space to the specified unsigned short type analog data value.

This function has a faster response time compared to SetOutAnalogDataUShort .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
