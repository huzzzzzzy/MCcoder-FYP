# wmx3Api::IO::GetInByteEx

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::GetInByteEx
- GetInByteEx
- WMX3APIFUNC GetInByteEx(int addr, unsigned char *pData);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC GetInByteEx ( int addr , unsigned char * pData )
```

## Documentation

```cpp
WMX3APIFUNC GetInByteEx ( int addr , unsigned char * pData )
```

Source: classwmx3_api_1_1_io.html#a45bd2bec6ee1e2d38b80ddfa657b2e35

Get the value of an input byte.

Parameters [in] addr The address of the byte to get. [out] pData A pointer to a unsigned char that will receive the data.

Remarks

This function has a faster response time compared to GetInByte .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .

This function obtains the input data that was read by the engine during the most recent interrupt (communication cycle).

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
