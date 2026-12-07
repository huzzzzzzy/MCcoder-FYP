# wmx3Api::IO::SetOutByteEx

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::SetOutByteEx
- SetOutByteEx
- WMX3APIFUNC SetOutByteEx(int addr, unsigned char data);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC SetOutByteEx ( int addr , unsigned char data )
```

## Documentation

```cpp
WMX3APIFUNC SetOutByteEx ( int addr , unsigned char data )
```

Source: classwmx3_api_1_1_io.html#a6a8a7efa44bbdc7e141c14c0f84736aa

Set the value of an output byte.

Parameters [in] addr The address of the byte to set. [in] data The value to set the byte to.

Remarks

This function has a faster response time compared to SetOutByte .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
