# wmx3Api::IO::GetOutBitMaskBit

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::GetOutBitMaskBit
- GetOutBitMaskBit
- WMX3APIFUNC GetOutBitMaskBit(int addr, int bit, unsigned char* pData);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC GetOutBitMaskBit ( int addr , int bit , unsigned char * pData )
```

## Documentation

```cpp
WMX3APIFUNC GetOutBitMaskBit ( int addr , int bit , unsigned char * pData )
```

Source: classwmx3_api_1_1_io.html#abb5ddd930f29255882106c20a0b02764

Get the bitmask of an output bit.

Parameters [in] addr The byte address of the bit to get. [in] bit The bit address of the bit to get. [out] pData A pointer to a unsigned char that will receive the data.

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
