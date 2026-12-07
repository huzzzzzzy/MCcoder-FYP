# wmx3Api::ecApi::Ecat::SetOutputBits

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::SetOutputBits
- SetOutputBits
- wmx3Api::ecApi::Ecat
- ECAPIFUNC SetOutputBits(int slaveId, int *pByte, int *pBit, unsigned char *pData, int count)
- ECAPIFUNC SetOutputBits(int masterId, int slaveId, int *pByte, int *pBit, unsigned char *pData, int count)

## Signatures

```cpp
ECAPIFUNC SetOutputBits ( int slaveId , int * pByte , int * pBit , unsigned char * pData , int count )
```

```cpp
ECAPIFUNC SetOutputBits ( int masterId , int slaveId , int * pByte , int * pBit , unsigned char * pData , int count )
```

## Overload 1

```cpp
ECAPIFUNC SetOutputBits ( int masterId , int slaveId , int * pByte , int * pBit , unsigned char * pData , int count )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a18fa93fa213f4c9a2f6a7a28c6789ebf

Set the value of multiple output bits for a slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave. [in] pByte A pointer to an int array that contains the byte addresses (within the slaves) of the output bits. The size of the array must
be equal to the count parameter. [in] pBit A pointer to an int array that contains the bit addresses of the output bits. The size of the array must be equal to the count parameter. [in] pData A pointer to an unsigned char array that
contains the values to set the bits to. The size of the array must be equal to the count parameter. [in] count The number of bits to set.

Remarks

This function is equivalent to calling the SetOutputBit function multiple times, but can be faster due to the reduced overhead. There is no limit to the number of bits that may be specified at once. pByte[0], pBit[0], and pData[0] specify
the first output bit to set, pByte[1], pBit[1], and pData[1] specify the second output bit to set, and so on. The bits can be specified in any order.

## Overload 2

```cpp
ECAPIFUNC SetOutputBits ( int slaveId , int * pByte , int * pBit , unsigned char * pData , int count )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#ab49e7f0f4a49dc26fad4387ae5562517

Set the value of multiple output bits for a slave.

Parameters [in] slaveId ID of the slave. [in] pByte A pointer to an int array that contains the byte addresses (within the slaves) of the output bits. The size of the array must be equal to the count parameter. [in] pBit A pointer to an int
array that contains the bit addresses of the output bits. The size of the array must be equal to the count parameter. [in] pData A pointer to an unsigned char array that contains the values to set the bits to. The size of the array must be
equal to the count parameter. [in] count The number of bits to set.

Remarks

This function is equivalent to calling the SetOutputBit function multiple times, but can be faster due to the reduced overhead. There is no limit to the number of bits that may be specified at once. pByte[0], pBit[0], and pData[0] specify
the first output bit to set, pByte[1], pBit[1], and pData[1] specify the second output bit to set, and so on. The bits can be specified in any order.
