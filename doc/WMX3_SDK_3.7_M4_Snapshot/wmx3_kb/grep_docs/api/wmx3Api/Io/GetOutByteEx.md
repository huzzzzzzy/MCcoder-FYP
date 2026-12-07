# wmx3Api::IO::GetOutByteEx

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::GetOutByteEx
- GetOutByteEx
- WMX3APIFUNC GetOutByteEx(int addr, unsigned char *pData);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC GetOutByteEx ( int addr , unsigned char * pData )
```

## Documentation

```cpp
WMX3APIFUNC GetOutByteEx ( int addr , unsigned char * pData )
```

Source: classwmx3_api_1_1_io.html#a26be59ac05fb34acdfe08d6ea139a294

Get the value of an output byte.

Parameters [in] addr The address of the byte to get. [out] pData A pointer to a unsigned char that will receive the data.

Remarks

This function has a faster response time compared to GetOutByte .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
