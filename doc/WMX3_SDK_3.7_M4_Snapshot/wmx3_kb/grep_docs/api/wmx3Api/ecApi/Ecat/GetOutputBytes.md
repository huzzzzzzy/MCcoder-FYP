# wmx3Api::ecApi::Ecat::GetOutputBytes

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::GetOutputBytes
- GetOutputBytes
- wmx3Api::ecApi::Ecat
- ECAPIFUNC GetOutputBytes(int slaveId, int byte, int size, unsigned char *pData)
- ECAPIFUNC GetOutputBytes(int masterId, int slaveId, int byte, int size, unsigned char *pData)

## Signatures

```cpp
ECAPIFUNC GetOutputBytes ( int slaveId , int byte , int size , unsigned char * pData )
```

```cpp
ECAPIFUNC GetOutputBytes ( int masterId , int slaveId , int byte , int size , unsigned char * pData )
```

## Overload 1

```cpp
ECAPIFUNC GetOutputBytes ( int masterId , int slaveId , int byte , int size , unsigned char * pData )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a038874009fd09920389abd449180da21

Get the value of multiple output bytes from a slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave. [in] byte The byte address (within the slave) of the head byte. [in] size The number of bytes to get. [out] pData A pointer to a char
array that will receive the data. The size of the array must be greater than or equal to the size parameter.

## Overload 2

```cpp
ECAPIFUNC GetOutputBytes ( int slaveId , int byte , int size , unsigned char * pData )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a5b9a48e84acbb944f63d25dd8508822a

Get the value of multiple output bytes from a slave.

Parameters [in] slaveId ID of the slave. [in] byte The byte address (within the slave) of the head byte. [in] size The number of bytes to get. [out] pData A pointer to a char array that will receive the data. The size of the array must be
greater than or equal to the size parameter.
