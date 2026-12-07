# wmx3Api::IO::GetInByte

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::GetInByte
- GetInByte
- WMX3APIFUNC GetInByte(int addr, unsigned char *pData);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC GetInByte ( int addr , unsigned char * pData )
```

## Documentation

```cpp
WMX3APIFUNC GetInByte ( int addr , unsigned char * pData )
```

Source: classwmx3_api_1_1_io.html#ade41f50db9d72b71510032bfeeeabcd6

Get the value of an input byte.

Parameters [in] addr The address of the byte to get. [out] pData A pointer to a unsigned char that will receive the data.

Remarks

This function obtains the input data that was read by the engine during the most recent interrupt (communication cycle).

It is recommended to use GetInByteEx for faster response.

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
