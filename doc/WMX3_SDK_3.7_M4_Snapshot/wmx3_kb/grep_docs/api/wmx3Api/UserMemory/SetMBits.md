# wmx3Api::UserMemory::SetMBits

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::UserMemory
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemory::SetMBits
- SetMBits
- WMX3APIFUNC SetMBits(unsigned int *pAddr, unsigned int *pBit, unsigned char *pData, unsigned int count);
- wmx3Api::UserMemory
- UserMemory

## Signatures

```cpp
WMX3APIFUNC SetMBits ( unsigned int * pAddr , unsigned int * pBit , unsigned char * pData , unsigned int count )
```

## Documentation

```cpp
WMX3APIFUNC SetMBits ( unsigned int * pAddr , unsigned int * pBit , unsigned char * pData , unsigned int count )
```

Source: classwmx3_api_1_1_user_memory.html#a86708c34bd0f534b75a6b7a0201255c0

Set the value of multiple user memory bits.

Parameters [in] pAddr A pointer to an int array that contains the byte addresses of the user memory bits. The size of the array must be equal to the count parameter. [in] pBit A pointer to an int array that contains the bit addresses of the
user memory bits. The size of the array must be equal to the count parameter. [in] pData A pointer to an unsigned char array that contains the values to set the bits to. The size of the array must be equal to the count parameter. [in] count
The number of bits to set.

Remarks

This function is equivalent to calling the SetMBit function multiple times, but can be faster due to the reduced overhead. There is no limit to the number of bits that may be specified at once. pAddr[0], pBit[0], and pData[0] specify the
first memory bit to set, pAddr[1], pBit[1], and pData[1] specify the second memory bit to set, and so on. The bits can be specified in any order.

The difference between the largest byte address and the smallest byte address specified to this function must be less than half of maxUserMemoryReadWriteBytes . If the difference exceeds this limit, an error will be returned.
