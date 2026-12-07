# wmx3Api::ecApi::Ecat::GetInputBit

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::GetInputBit
- GetInputBit
- wmx3Api::ecApi::Ecat
- ECAPIFUNC GetInputBit(int slaveId, int byte, int bit, unsigned char *pData)
- ECAPIFUNC GetInputBit(int masterId, int slaveId, int byte, int bit, unsigned char *pData)

## Signatures

```cpp
ECAPIFUNC GetInputBit ( int slaveId , int byte , int bit , unsigned char * pData )
```

```cpp
ECAPIFUNC GetInputBit ( int masterId , int slaveId , int byte , int bit , unsigned char * pData )
```

## Overload 1

```cpp
ECAPIFUNC GetInputBit ( int masterId , int slaveId , int byte , int bit , unsigned char * pData )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#abd9f5d6e8dbd2d6c8228cc75d063860f

Get the value of an input bit from a slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave. [in] byte The byte address (within the slave) of the bit to get. [in] bit The bit offset of the bit to get. [out] pData A pointer to a
char that will receive the data.

## Overload 2

```cpp
ECAPIFUNC GetInputBit ( int slaveId , int byte , int bit , unsigned char * pData )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a7386a2aa7f5ef472bb04371dff1d8bc6

Get the value of an input bit from a slave.

Parameters [in] slaveId ID of the slave. [in] byte The byte address (within the slave) of the bit to get. [in] bit The bit offset of the bit to get. [out] pData A pointer to a char that will receive the data.
