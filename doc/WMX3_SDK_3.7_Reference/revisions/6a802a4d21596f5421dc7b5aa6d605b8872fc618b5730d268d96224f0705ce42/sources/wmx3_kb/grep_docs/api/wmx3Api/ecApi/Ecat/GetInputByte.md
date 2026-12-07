# wmx3Api::ecApi::Ecat::GetInputByte

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::ecApi::Ecat

Aliases:
- wmx3Api::ecApi::Ecat::GetInputByte
- GetInputByte
- wmx3Api::ecApi::Ecat
- ECAPIFUNC GetInputByte(int slaveId, int byte, unsigned char *pData)
- ECAPIFUNC GetInputByte(int masterId, int slaveId, int byte, unsigned char *pData)

## Signatures

```cpp
ECAPIFUNC GetInputByte ( int slaveId , int byte , unsigned char * pData )
```

```cpp
ECAPIFUNC GetInputByte ( int masterId , int slaveId , int byte , unsigned char * pData )
```

## Overload 1

```cpp
ECAPIFUNC GetInputByte ( int masterId , int slaveId , int byte , unsigned char * pData )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#ac70d05caa71d2246a43601eb5a9b5e0e

Get the value of an input byte from a slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave. [in] byte The byte address (within the slave) of the byte to get. [out] pData A pointer to a char that will receive the data.

## Overload 2

```cpp
ECAPIFUNC GetInputByte ( int slaveId , int byte , unsigned char * pData )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a8971840456f8a9f8f87db5f04443d2a0

Get the value of an input byte from a slave.

Parameters [in] slaveId ID of the slave. [in] byte The byte address (within the slave) of the byte to get. [out] pData A pointer to a char that will receive the data.
