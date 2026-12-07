# wmx3Api::IO::SetOutByte

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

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
