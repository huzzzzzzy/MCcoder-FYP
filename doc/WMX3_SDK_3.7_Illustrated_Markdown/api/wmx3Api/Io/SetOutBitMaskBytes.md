# wmx3Api::IO::SetOutBitMaskBytes

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment
Reference scope: project SDK 3.7


Kind: method family
Owner: wmx3Api::IO

Aliases:
- wmx3Api::IO::SetOutBitMaskBytes
- SetOutBitMaskBytes
- WMX3APIFUNC SetOutBitMaskBytes(int addr, int size, unsigned char* pData);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC SetOutBitMaskBytes ( int addr , int size , unsigned char * pData )
```

## Documentation

```cpp
WMX3APIFUNC SetOutBitMaskBytes ( int addr , int size , unsigned char * pData )
```

Source: classwmx3_api_1_1_io.html#ae398aea89a210d59e04ac7f08f00b155

Set the bitmask of multiple output bytes.

Parameters [in] addr The byte address of the head byte. [in] size The number of bytes to set. [in] pData A pointer to a unsigned char array that contains the values to set the bytes to. The size of the array must be greater than or equal to
the size parameter.

Remarks

This function does not set the specified data atomically. If the data is read by another thread at the same time, partially updated data may be read.

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
