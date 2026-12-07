# wmx3Api::IO::SetOutBitMaskBit

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::SetOutBitMaskBit
- SetOutBitMaskBit
- WMX3APIFUNC SetOutBitMaskBit(int addr, int bit, unsigned char data);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC SetOutBitMaskBit ( int addr , int bit , unsigned char data )
```

## Documentation

```cpp
WMX3APIFUNC SetOutBitMaskBit ( int addr , int bit , unsigned char data )
```

Source: classwmx3_api_1_1_io.html#ad350142fccc2e95f631002610251f5b7

Set the bitmask of output bit.

Parameters [in] addr The byte address of the bit to set. [in] bit The bit address of the bit to set. [in] data The value to set the bit to.

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
