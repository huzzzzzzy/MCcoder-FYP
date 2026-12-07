# wmx3Api::ecApi::Ecat::GetOutputByte

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::GetOutputByte
- GetOutputByte
- wmx3Api::ecApi::Ecat
- ECAPIFUNC GetOutputByte(int slaveId, int byte, unsigned char *pData)
- ECAPIFUNC GetOutputByte(int masterId, int slaveId, int byte, unsigned char *pData)

## Signatures

```cpp
ECAPIFUNC GetOutputByte ( int slaveId , int byte , unsigned char * pData )
```

```cpp
ECAPIFUNC GetOutputByte ( int masterId , int slaveId , int byte , unsigned char * pData )
```

## Overload 1

```cpp
ECAPIFUNC GetOutputByte ( int masterId , int slaveId , int byte , unsigned char * pData )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a1a2b207f4188502e83ed6585d983d1a0

Get the value of an output byte from a slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave. [in] byte The byte address (within the slave) of the byte to get. [out] pData A pointer to a char that will receive the data.

## Overload 2

```cpp
ECAPIFUNC GetOutputByte ( int slaveId , int byte , unsigned char * pData )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a5b605824f29ac72342e657d6ce723f85

Get the value of an output byte from a slave.

Parameters [in] slaveId ID of the slave. [in] byte The byte address (within the slave) of the byte to get. [out] pData A pointer to a char that will receive the data.
