# wmx3Api::IO::SetOutBitEx

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::SetOutBitEx
- SetOutBitEx
- WMX3APIFUNC SetOutBitEx(int addr, int bit, unsigned char data);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC SetOutBitEx ( int addr , int bit , unsigned char data )
```

## Documentation

```cpp
WMX3APIFUNC SetOutBitEx ( int addr , int bit , unsigned char data )
```

Source: classwmx3_api_1_1_io.html#a53dd3c3e281bf0eb2aeec00274c8f2bd

Set the value of an output bit.

Parameters [in] addr The byte address of the bit to set. [in] bit The bit address of the bit to set. [in] data The value to set the bit to.

Remarks

This function has a faster response time compared to SetOutBit .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
