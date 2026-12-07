# wmx3Api::IO::GetOutBytes

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment
Reference scope: project SDK 3.7


Kind: method family
Owner: wmx3Api::IO

Aliases:
- wmx3Api::IO::GetOutBytes
- GetOutBytes
- WMX3APIFUNC GetOutBytes(int addr, int size, unsigned char *pData);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC GetOutBytes ( int addr , int size , unsigned char * pData )
```

## Documentation

```cpp
WMX3APIFUNC GetOutBytes ( int addr , int size , unsigned char * pData )
```

Source: classwmx3_api_1_1_io.html#a04b28496de5dbe420847882410eb60a3

Get the value of multiple output bytes.

Parameters [in] addr The byte address of the head byte. [in] size The number of bytes to get. [out] pData A pointer to a unsigned char array that will receive the data. The size of the array must be greater than or equal to the size
parameter.

Remarks

This function does not read the specified data atomically. If the data is overwritten by another thread at the same time, partially updated data may be read.

It is recommended to use GetOutBytesEx for faster response.

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
