# wmx3Api::IO::GetInBitEx

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::GetInBitEx
- GetInBitEx
- WMX3APIFUNC GetInBitEx(int addr, int bit, unsigned char *pData);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC GetInBitEx ( int addr , int bit , unsigned char * pData )
```

## Documentation

```cpp
WMX3APIFUNC GetInBitEx ( int addr , int bit , unsigned char * pData )
```

Source: classwmx3_api_1_1_io.html#a5daee926eabb0810205edf3700f79df6

Get the value of an input bit.

Parameters [in] addr The byte address of the bit to get. [in] bit The bit address of the bit to get. [out] pData A pointer to a unsigned char that will receive the data.

Remarks

This function has a faster response time compared to GetInBit .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .

This function obtains the input data that was read by the engine during the most recent interrupt (communication cycle).

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
