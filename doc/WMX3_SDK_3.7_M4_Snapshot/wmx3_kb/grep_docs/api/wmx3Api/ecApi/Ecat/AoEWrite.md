# wmx3Api::ecApi::Ecat::AoEWrite

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::AoEWrite
- AoEWrite
- wmx3Api::ecApi::Ecat
- ECAPIFUNC AoEWrite(int slaveId, unsigned char targetNetId[6], unsigned short targetPort, unsigned int indexGroup, unsigned int indexOffset, unsigned int writeLength, unsigned char* writeAoEData, unsigned int* errCode, unsigned int
  waitTime = 0, EcAoESender* sender = NULL)
- ECAPIFUNC AoEWrite(int masterId, int slaveId, unsigned char targetNetId[6], unsigned short targetPort, unsigned int indexGroup, unsigned int indexOffset, unsigned int writeLength, unsigned char* writeAoEData, unsigned int* errCode,
  unsigned int waitTime = 0, EcAoESender* sender = NULL)
- ECAPIFUNC AoEWrite(int slaveId, unsigned char targetNetId[6], unsigned short targetPort, unsigned int indexGroup, unsigned int indexOffset, unsigned int writeLength, unsigned char* writeAoEData, EcAoEWriteCallBack callbackFunc, unsigned
  int waitTime, EcAoESender* sender = NULL)
- ECAPIFUNC AoEWrite(int masterId, int slaveId, unsigned char targetNetId[6], unsigned short targetPort, unsigned int indexGroup, unsigned int indexOffset, unsigned int writeLength, unsigned char* writeAoEData, EcAoEWriteCallBack
  callbackFunc, unsigned int waitTime, EcAoESender* sender = NULL)

## Signatures

```cpp
ECAPIFUNC AoEWrite ( int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned int indexGroup , unsigned int indexOffset , unsigned int writeLength , unsigned char * writeAoEData , unsigned int * errCode , unsigned
int waitTime = 0 , EcAoESender * sender = NULL )
```

```cpp
ECAPIFUNC AoEWrite ( int masterId , int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned int indexGroup , unsigned int indexOffset , unsigned int writeLength , unsigned char * writeAoEData , unsigned int *
errCode , unsigned int waitTime = 0 , EcAoESender * sender = NULL )
```

```cpp
ECAPIFUNC AoEWrite ( int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned int indexGroup , unsigned int indexOffset , unsigned int writeLength , unsigned char * writeAoEData , EcAoEWriteCallBack callbackFunc ,
unsigned int waitTime , EcAoESender * sender = NULL )
```

```cpp
ECAPIFUNC AoEWrite ( int masterId , int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned int indexGroup , unsigned int indexOffset , unsigned int writeLength , unsigned char * writeAoEData , EcAoEWriteCallBack
callbackFunc , unsigned int waitTime , EcAoESender * sender = NULL )
```

## Overload 1

```cpp
ECAPIFUNC AoEWrite ( int masterId , int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned int indexGroup , unsigned int indexOffset , unsigned int writeLength , unsigned char * writeAoEData , EcAoEWriteCallBack
callbackFunc , unsigned int waitTime , EcAoESender * sender = NULL )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a27c1d0c11031309cec5afd099e818f42

Write AoE data to the specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave to which AoE data will be written. [in] targetNetId Target NetId. [in] targetPort Target port. [in] indexGroup Index group. [in]
indexOffset Index offset. [in] writeLength AoE data length to write. [in] writeAoEData A pointer to the data which will be written to AoE. [in] callbackFunc A pointer to a callback function which will be called when the process of AoE write
is done. [in] waitTime An error will be returned if the AoE write process is not finished within the specified wait time. [in] sender Use the specified sender info for AoEWrite.

## Overload 2

```cpp
ECAPIFUNC AoEWrite ( int masterId , int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned int indexGroup , unsigned int indexOffset , unsigned int writeLength , unsigned char * writeAoEData , unsigned int *
errCode , unsigned int waitTime = 0 , EcAoESender * sender = NULL )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#af77ae45934140e128472726751383ea5

Write AoE data to the specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave to which AoE data will be written. [in] targetNetId Target NetId. [in] targetPort Target port. [in] indexGroup Index group. [in]
indexOffset Index offset. [in] writeLength AoE data length to write. [in] writeAoEData A pointer to the data which will be written to AoE. [out] errCode A pointer to an unsigned int type to which the AoE error code from the slave will be
filled in if there is any. [in] waitTime An error will be returned if the AoEWrite process is not finished within the specified wait time. [in] sender Use the specified sender info for AoEWrite.

## Overload 3

```cpp
ECAPIFUNC AoEWrite ( int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned int indexGroup , unsigned int indexOffset , unsigned int writeLength , unsigned char * writeAoEData , EcAoEWriteCallBack callbackFunc ,
unsigned int waitTime , EcAoESender * sender = NULL )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#aa4f84dcc0a4281067f87d303c87f6cbb

Write AoE data to the specified slave.

Parameters [in] slaveId ID of the slave to which AoE data will be written. [in] targetNetId Target NetId. [in] targetPort Target port. [in] indexGroup Index group. [in] indexOffset Index offset. [in] writeLength AoE data length to write.
[in] writeAoEData A pointer to the data which will be written to AoE. [in] callbackFunc A pointer to a callback function which will be called when the process of AoE write is done. [in] waitTime An error will be returned if the AoE write
process is not finished within the specified wait time. [in] sender Use the specified sender info for AoEWrite.

## Overload 4

```cpp
ECAPIFUNC AoEWrite ( int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned int indexGroup , unsigned int indexOffset , unsigned int writeLength , unsigned char * writeAoEData , unsigned int * errCode , unsigned
int waitTime = 0 , EcAoESender * sender = NULL )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a804827e4d2fa2c98b30ccdd337ff4032

Write AoE data to the specified slave.

Parameters [in] slaveId ID of the slave to which AoE data will be written. [in] targetNetId Target NetId. [in] targetPort Target port. [in] indexGroup Index group. [in] indexOffset Index offset. [in] writeLength AoE data length to write.
[in] writeAoEData A pointer to the data which will be written to AoE. [out] errCode A pointer to an unsigned int type to which the AoE error code from the slave will be filled in if there is any. [in] waitTime An error will be returned if
the AoEWrite process is not finished within the specified wait time. [in] sender Use the specified sender info for AoEWrite.
