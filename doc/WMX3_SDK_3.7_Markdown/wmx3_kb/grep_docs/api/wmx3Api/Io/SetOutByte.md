# wmx3Api::IO::SetOutByte

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment
Reference scope: project SDK 3.7


Kind: method family
Owner: wmx3Api::IO

Aliases:
- wmx3Api::IO::SetOutByte
- SetOutByte
- WMX3APIFUNC SetOutByte(int addr, unsigned char data);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC SetOutByte ( int addr , unsigned char data )
```

## Documentation

```cpp
WMX3APIFUNC SetOutByte ( int addr , unsigned char data )
```

Source: classwmx3_api_1_1_io.html#ac13e33a6c4bbe503e4de1962d77c8b28

Set the value of an output byte.

Parameters [in] addr The address of the byte to set. [in] data The value to set the byte to.

Remarks

It is recommended to use SetOutByteEx for faster response.

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
