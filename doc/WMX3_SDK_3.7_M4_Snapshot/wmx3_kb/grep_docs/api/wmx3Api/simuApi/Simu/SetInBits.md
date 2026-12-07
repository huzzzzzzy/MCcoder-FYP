# wmx3Api::simuApi::Simu::SetInBits

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::simuApi::Simu
Manual version: 3.6u1

Aliases:
- wmx3Api::simuApi::Simu::SetInBits
- SetInBits
- wmx3Api::simuApi::Simu

## Signatures

```cpp
SIMUAPIFUNC SetInBits ( int * pByte , int * pBit , unsigned char * pData , int count )
```

## Documentation

```cpp
SIMUAPIFUNC SetInBits ( int * pByte , int * pBit , unsigned char * pData , int count )
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#a60a5c7893292f47e65b1abec4d5accfb

Set the value of multiple simulator input bits.

Parameters [in] pByte A pointer to an int array that contains the byte addresses of the input bits. The size of the array must be equal to the count parameter. [in] pBit A pointer to an int array that contains the bit addresses of the input
bits. The size of the array must be equal to the count parameter. [in] pData A pointer to an unsigned char array that contains the values to set the bits to. The size of the array must be equal to the count parameter. [in] count The number
of bits to set.

Remarks

This function is equivalent to calling the SetInBit function multiple times, but can be faster due to the reduced overhead. There is no limit to the number of bits that may be specified at once. pByte[0], pBit[0], and pData[0] specify the
first input bit to set, pByte[1], pBit[1], and pData[1] specify the second input bit to set, and so on. The bits can be specified in any order.

The input bits will be updated during the next communication cycle.
