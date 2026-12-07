# wmx3Api::IO::GetOutByte

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::GetOutByte
- GetOutByte
- WMX3APIFUNC GetOutByte(int addr, unsigned char *pData);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC GetOutByte ( int addr , unsigned char * pData )
```

## Documentation

```cpp
WMX3APIFUNC GetOutByte ( int addr , unsigned char * pData )
```

Source: classwmx3_api_1_1_io.html#a90fe9137b924b13b60f7878cb9d0d080

Get the value of an output byte.

Parameters [in] addr The address of the byte to get. [out] pData A pointer to a unsigned char that will receive the data.

Remarks

It is recommended to use GetOutByteEx for faster response.

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
