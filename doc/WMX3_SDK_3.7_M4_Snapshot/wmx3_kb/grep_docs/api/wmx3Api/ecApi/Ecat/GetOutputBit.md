# wmx3Api::ecApi::Ecat::GetOutputBit

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::GetOutputBit
- GetOutputBit
- wmx3Api::ecApi::Ecat
- ECAPIFUNC GetOutputBit(int slaveId, int byte, int bit, unsigned char *pData)
- ECAPIFUNC GetOutputBit(int masterId, int slaveId, int byte, int bit, unsigned char *pData)

## Signatures

```cpp
ECAPIFUNC GetOutputBit ( int slaveId , int byte , int bit , unsigned char * pData )
```

```cpp
ECAPIFUNC GetOutputBit ( int masterId , int slaveId , int byte , int bit , unsigned char * pData )
```

## Overload 1

```cpp
ECAPIFUNC GetOutputBit ( int masterId , int slaveId , int byte , int bit , unsigned char * pData )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a1855de256ec4ba7623379e316ad4927a

Get the value of an output bit from a slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave. [in] byte The byte address (within the slave) of the bit to get. [in] bit The bit offset of the bit to get. [out] pData A pointer to a
char that will receive the data.

## Overload 2

```cpp
ECAPIFUNC GetOutputBit ( int slaveId , int byte , int bit , unsigned char * pData )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a1b834f5ce00fa506375358d9d9876ff7

Get the value of an output bit from a slave.

Parameters [in] slaveId ID of the slave. [in] byte The byte address (within the slave) of the bit to get. [in] bit The bit offset of the bit to get. [out] pData A pointer to a char that will receive the data.
