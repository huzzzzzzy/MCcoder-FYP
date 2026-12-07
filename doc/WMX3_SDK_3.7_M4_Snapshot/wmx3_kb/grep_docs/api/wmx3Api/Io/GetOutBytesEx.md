# wmx3Api::IO::GetOutBytesEx

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::GetOutBytesEx
- GetOutBytesEx
- WMX3APIFUNC GetOutBytesEx(int addr, int size, unsigned char *pData);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC GetOutBytesEx ( int addr , int size , unsigned char * pData )
```

## Documentation

```cpp
WMX3APIFUNC GetOutBytesEx ( int addr , int size , unsigned char * pData )
```

Source: classwmx3_api_1_1_io.html#a570db24f10af0c14d88be4c662a13644

Get the value of multiple output bytes.

Parameters [in] addr The byte address of the head byte. [in] size The number of bytes to get. [out] pData A pointer to a unsigned char array that will receive the data. The size of the array must be greater than or equal to the size
parameter.

Remarks

This function has a faster response time compared to GetOutBytes .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
