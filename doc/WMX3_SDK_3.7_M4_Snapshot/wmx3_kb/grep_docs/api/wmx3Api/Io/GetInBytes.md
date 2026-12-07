# wmx3Api::IO::GetInBytes

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::GetInBytes
- GetInBytes
- WMX3APIFUNC GetInBytes(int addr, int size,unsigned char *pData);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC GetInBytes ( int addr , int size , unsigned char * pData )
```

## Documentation

```cpp
WMX3APIFUNC GetInBytes ( int addr , int size , unsigned char * pData )
```

Source: classwmx3_api_1_1_io.html#a5449aeb428b5a0973601b00bbfe2a8ad

Get the value of multiple input bytes.

Parameters [in] addr The byte address of the head byte. [in] size The number of bytes to get. [out] pData A pointer to a unsigned char array that will receive the data. The size of the array must be greater than or equal to the size
parameter.

Remarks

This function obtains the input data that was read by the engine during the most recent interrupt (communication cycle).

This function does not read the specified data atomically. If the data is overwritten by another thread at the same time (for example, if a communication interrupt occurs), partially updated data may be read.

It is recommended to use GetInBytesEx for faster response.

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
