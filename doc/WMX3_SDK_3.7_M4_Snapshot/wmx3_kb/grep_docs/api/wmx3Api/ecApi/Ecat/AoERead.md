# wmx3Api::ecApi::Ecat::AoERead

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::AoERead
- AoERead
- wmx3Api::ecApi::Ecat
- ECAPIFUNC AoERead(int slaveId, unsigned char targetNetId[6], unsigned short targetPort, unsigned int indexGroup, unsigned int indexOffset, unsigned int readLength, unsigned char* readAoEBuff, unsigned int* errCode, unsigned int waitTime =
  0, EcAoESender* sender = NULL)
- ECAPIFUNC AoERead(int masterId, int slaveId, unsigned char targetNetId[6], unsigned short targetPort, unsigned int indexGroup, unsigned int indexOffset, unsigned int readLength, unsigned char* readAoEBuff, unsigned int* errCode, unsigned
  int waitTime = 0, EcAoESender* sender = NULL)
- ECAPIFUNC AoERead(int slaveId, unsigned char targetNetId[6], unsigned short targetPort, unsigned int indexGroup, unsigned int indexOffset, unsigned int readLength, EcAoEReadCallBack callbackFunc, unsigned int waitTime, EcAoESender* sender
  = NULL)
- ECAPIFUNC AoERead(int masterId, int slaveId, unsigned char targetNetId[6], unsigned short targetPort, unsigned int indexGroup, unsigned int indexOffset, unsigned int readLength, EcAoEReadCallBack callbackFunc, unsigned int waitTime,
  EcAoESender* sender = NULL)

## Signatures

```cpp
ECAPIFUNC AoERead ( int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned int indexGroup , unsigned int indexOffset , unsigned int readLength , unsigned char * readAoEBuff , unsigned int * errCode , unsigned int
waitTime = 0 , EcAoESender * sender = NULL )
```

```cpp
ECAPIFUNC AoERead ( int masterId , int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned int indexGroup , unsigned int indexOffset , unsigned int readLength , unsigned char * readAoEBuff , unsigned int * errCode
, unsigned int waitTime = 0 , EcAoESender * sender = NULL )
```

```cpp
ECAPIFUNC AoERead ( int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned int indexGroup , unsigned int indexOffset , unsigned int readLength , EcAoEReadCallBack callbackFunc , unsigned int waitTime , EcAoESender
* sender = NULL )
```

```cpp
ECAPIFUNC AoERead ( int masterId , int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned int indexGroup , unsigned int indexOffset , unsigned int readLength , EcAoEReadCallBack callbackFunc , unsigned int
waitTime , EcAoESender * sender = NULL )
```

## Overload 1

```cpp
ECAPIFUNC AoERead ( int masterId , int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned int indexGroup , unsigned int indexOffset , unsigned int readLength , EcAoEReadCallBack callbackFunc , unsigned int
waitTime , EcAoESender * sender = NULL )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a07587a9494dac3a574c7c14fb650f5d0

Read AoE data from the specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave from which AoE data will be read. [in] targetNetId Target NetId. [in] targetPort Target port. [in] indexGroup Index group. [in] indexOffset
Index offset. [in] readLength AoE data length to read. [in] callbackFunc A pointer to a callback function which will be called when the process of AoE read is done. [in] waitTime An error will be returned if the AoE read process is not
finished within the specified wait time. [in] sender Use the specified sender info for AoERead.

## Overload 2

```cpp
ECAPIFUNC AoERead ( int masterId , int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned int indexGroup , unsigned int indexOffset , unsigned int readLength , unsigned char * readAoEBuff , unsigned int * errCode
, unsigned int waitTime = 0 , EcAoESender * sender = NULL )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a446dbe536dfca29a48e99da224f8103b

Read AoE data from the specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave from which AoE data will be read. [in] targetNetId Target NetId. [in] targetPort Target port. [in] indexGroup Index group. [in] indexOffset
Index offset. [in] readLength AoE data length to read. [out] readAoEBuff A pointer to the buffer to which the read AoE data will be filled in. [out] errCode A pointer to an unsigned int type to which the AoE error code from the slave will
be filled in if there is any. [in] waitTime An error will be returned if the AoERead process is not finished within the specified wait time. [in] sender Use the specified sender info for AoERead.

## Overload 3

```cpp
ECAPIFUNC AoERead ( int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned int indexGroup , unsigned int indexOffset , unsigned int readLength , EcAoEReadCallBack callbackFunc , unsigned int waitTime , EcAoESender
* sender = NULL )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a57fd4a7e6fe1f6b609d75cbab5f5adc7

Read AoE data from the specified slave.

Parameters [in] slaveId ID of the slave from which AoE data will be read. [in] targetNetId Target NetId. [in] targetPort Target port. [in] indexGroup Index group. [in] indexOffset Index offset. [in] readLength AoE data length to read. [in]
callbackFunc A pointer to a callback function which will be called when the process of AoE read is done. [in] waitTime An error will be returned if the AoE read process is not finished within the specified wait time. [in] sender Use the
specified sender info for AoERead.

## Overload 4

```cpp
ECAPIFUNC AoERead ( int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned int indexGroup , unsigned int indexOffset , unsigned int readLength , unsigned char * readAoEBuff , unsigned int * errCode , unsigned int
waitTime = 0 , EcAoESender * sender = NULL )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#ab6c57522d0498633fdd8cdf937f65ba4

Read AoE data from the specified slave.

Parameters [in] slaveId ID of the slave from which AoE data will be read. [in] targetNetId Target NetId. [in] targetPort Target port. [in] indexGroup Index group. [in] indexOffset Index offset. [in] readLength AoE data length to read. [out]
readAoEBuff A pointer to the buffer to which the read AoE data will be filled in. [out] errCode A pointer to an unsigned int type to which the AoE error code from the slave will be filled in if there is any. [in] waitTime An error will be
returned if the AoERead process is not finished within the specified wait time. [in] sender Use the specified sender info for AoERead.
