# wmx3Api::IO::SetOutBitsEx

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::SetOutBitsEx
- SetOutBitsEx
- WMX3APIFUNC SetOutBitsEx(int *pAddr, int *pBit, unsigned char *pData, int count);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC SetOutBitsEx ( int * pAddr , int * pBit , unsigned char * pData , int count )
```

## Documentation

```cpp
WMX3APIFUNC SetOutBitsEx ( int * pAddr , int * pBit , unsigned char * pData , int count )
```

Source: classwmx3_api_1_1_io.html#aad6229fed81ccc17a0e6b998aafb7f1d

Set the value of multiple output bits.

Parameters [in] pAddr A pointer to an int array that contains the byte addresses of the output bits. The size of the array must be equal to the count parameter. [in] pBit A pointer to an int array that contains the bit addresses of the
output bits. The size of the array must be equal to the count parameter. [in] pData A pointer to an unsigned char array that contains the values to set the bits to. The size of the array must be equal to the count parameter. [in] count The
number of bits to set.

Remarks

This function is equivalent to calling the SetOutBit function multiple times, but can be faster due to the reduced overhead. There is no limit to the number of bits that may be specified at once. pAddr[0], pBit[0], and pData[0] specify the
first output bit to set, pAddr[1], pBit[1], and pData[1] specify the second output bit to set, and so on. The bits can be specified in any order.

This function has a faster response time compared to SetOutBits .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
