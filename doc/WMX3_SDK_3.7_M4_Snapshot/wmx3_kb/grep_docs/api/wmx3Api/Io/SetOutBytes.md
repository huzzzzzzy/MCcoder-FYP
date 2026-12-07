# wmx3Api::IO::SetOutBytes

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::SetOutBytes
- SetOutBytes
- WMX3APIFUNC SetOutBytes(int addr, int size, unsigned char *pData);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC SetOutBytes ( int addr , int size , unsigned char * pData )
```

## Documentation

```cpp
WMX3APIFUNC SetOutBytes ( int addr , int size , unsigned char * pData )
```

Source: classwmx3_api_1_1_io.html#a8e7b86c3e92e71142f7a8696f28d9e3e

Set the value of multiple output bytes.

Parameters [in] addr The byte address of the head byte. [in] size The number of bytes to set. [in] pData A pointer to a unsigned char array that contains the values to set the bytes to. The size of the array must be greater than or equal to
the size parameter.

Remarks

This function does not set the specified data atomically. If the data is read by another thread at the same time, partially updated data may be read.

It is recommended to use SetOutBytesEx for faster response.

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
