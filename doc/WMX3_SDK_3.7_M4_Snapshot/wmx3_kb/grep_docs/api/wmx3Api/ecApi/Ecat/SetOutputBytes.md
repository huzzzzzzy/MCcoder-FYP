# wmx3Api::ecApi::Ecat::SetOutputBytes

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::SetOutputBytes
- SetOutputBytes
- wmx3Api::ecApi::Ecat
- ECAPIFUNC SetOutputBytes(int slaveId, int byte, int size, unsigned char *pData)
- ECAPIFUNC SetOutputBytes(int masterId, int slaveId, int byte, int size, unsigned char *pData)

## Signatures

```cpp
ECAPIFUNC SetOutputBytes ( int slaveId , int byte , int size , unsigned char * pData )
```

```cpp
ECAPIFUNC SetOutputBytes ( int masterId , int slaveId , int byte , int size , unsigned char * pData )
```

## Overload 1

```cpp
ECAPIFUNC SetOutputBytes ( int masterId , int slaveId , int byte , int size , unsigned char * pData )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a2d863b97ef61c7152ed2ee5c2a97997a

Set the value of multiple output bytes for a slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave. [in] byte The byte address (within the slave) of the head byte. [in] size The number of bytes to set. [in] pData A pointer to a char array
that contains the values to set the bytes to. The size of the array must be greater than or equal to the size parameter.

## Overload 2

```cpp
ECAPIFUNC SetOutputBytes ( int slaveId , int byte , int size , unsigned char * pData )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a7a870b4b201be59f7b3202a1c586949b

Set the value of multiple output bytes for a slave.

Parameters [in] slaveId ID of the slave. [in] byte The byte address (within the slave) of the head byte. [in] size The number of bytes to set. [in] pData A pointer to a char array that contains the values to set the bytes to. The size of
the array must be greater than or equal to the size parameter.
