# wmx3Api::UserMemory::SetMBitsEx

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::UserMemory
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemory::SetMBitsEx
- SetMBitsEx
- WMX3APIFUNC SetMBitsEx(unsigned int *pAddr, unsigned int *pBit, unsigned char *pData, unsigned int count);
- wmx3Api::UserMemory
- UserMemory

## Signatures

```cpp
WMX3APIFUNC SetMBitsEx ( unsigned int * pAddr , unsigned int * pBit , unsigned char * pData , unsigned int count )
```

## Documentation

```cpp
WMX3APIFUNC SetMBitsEx ( unsigned int * pAddr , unsigned int * pBit , unsigned char * pData , unsigned int count )
```

Source: classwmx3_api_1_1_user_memory.html#ae7ebfb5eaba82fa8e2a462f146b6f84e

Set the value of multiple user memory bits.

Parameters [in] pAddr A pointer to an int array that contains the byte addresses of the user memory bits. The size of the array must be equal to the count parameter. [in] pBit A pointer to an int array that contains the bit addresses of the
user memory bits. The size of the array must be equal to the count parameter. [in] pData A pointer to an unsigned char array that contains the values to set the bits to. The size of the array must be equal to the count parameter. [in] count
The number of bits to set.

Remarks

This function is equivalent to calling the SetMBit function multiple times, but can be faster due to the reduced overhead. There is no limit to the number of bits that may be specified at once. pAddr[0], pBit[0], and pData[0] specify the
first user memory bit to set, pAddr[1], pBit[1], and pData[1] specify the second user memory bit to set, and so on. The bits can be specified in any order.

This function has a faster response time compared to SetMBits .

Unlike the SetMBits function, the difference between the largest byte address and the smallest byte address can be equal to or larger than half of maxUserMemoryReadWriteBytes .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .
