# wmx3Api::ecApi::Ecat::AoEReadWrite

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::AoEReadWrite
- AoEReadWrite
- wmx3Api::ecApi::Ecat
- ECAPIFUNC AoEReadWrite(int slaveId, unsigned char targetNetId[6], unsigned short targetPort, unsigned int indexGroup, unsigned int indexOffset, unsigned int readLength, unsigned char* readAoEBuff, unsigned int writeLength, unsigned char*
  writeAoEData, unsigned int* errCode, unsigned int waitTime = 0, EcAoESender* sender = NULL)
- ECAPIFUNC AoEReadWrite(int masterId, int slaveId, unsigned char targetNetId[6], unsigned short targetPort, unsigned int indexGroup, unsigned int indexOffset, unsigned int readLength, unsigned char* readAoEBuff, unsigned int writeLength,
  unsigned char* writeAoEData, unsigned int* errCode, unsigned int waitTime = 0, EcAoESender* sender = NULL)
- ECAPIFUNC AoEReadWrite(int slaveId, unsigned char targetNetId[6], unsigned short targetPort, unsigned int indexGroup, unsigned int indexOffset, unsigned int readLength, unsigned int writeLength, unsigned char* writeAoEData,
  EcAoEReadCallBack callbackFunc, unsigned int waitTime, EcAoESender* sender = NULL)
- ECAPIFUNC AoEReadWrite(int masterId, int slaveId, unsigned char targetNetId[6], unsigned short targetPort, unsigned int indexGroup, unsigned int indexOffset, unsigned int readLength, unsigned int writeLength, unsigned char* writeAoEData,
  EcAoEReadCallBack callbackFunc, unsigned int waitTime, EcAoESender* sender = NULL)

## Signatures

```cpp
ECAPIFUNC AoEReadWrite ( int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned int indexGroup , unsigned int indexOffset , unsigned int readLength , unsigned char * readAoEBuff , unsigned int writeLength ,
unsigned char * writeAoEData , unsigned int * errCode , unsigned int waitTime = 0 , EcAoESender * sender = NULL )
```

```cpp
ECAPIFUNC AoEReadWrite ( int masterId , int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned int indexGroup , unsigned int indexOffset , unsigned int readLength , unsigned char * readAoEBuff , unsigned int
writeLength , unsigned char * writeAoEData , unsigned int * errCode , unsigned int waitTime = 0 , EcAoESender * sender = NULL )
```

```cpp
ECAPIFUNC AoEReadWrite ( int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned int indexGroup , unsigned int indexOffset , unsigned int readLength , unsigned int writeLength , unsigned char * writeAoEData ,
EcAoEReadCallBack callbackFunc , unsigned int waitTime , EcAoESender * sender = NULL )
```

```cpp
ECAPIFUNC AoEReadWrite ( int masterId , int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned int indexGroup , unsigned int indexOffset , unsigned int readLength , unsigned int writeLength , unsigned char *
writeAoEData , EcAoEReadCallBack callbackFunc , unsigned int waitTime , EcAoESender * sender = NULL )
```

## Overload 1

```cpp
ECAPIFUNC AoEReadWrite ( int masterId , int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned int indexGroup , unsigned int indexOffset , unsigned int readLength , unsigned char * readAoEBuff , unsigned int
writeLength , unsigned char * writeAoEData , unsigned int * errCode , unsigned int waitTime = 0 , EcAoESender * sender = NULL )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a06f27953c54f74691f2c897305347c48

Read and write AoE data from and to the specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave to which AoE control data will be written. [in] targetNetId Target NetId. [in] targetPort Target port. [in] indexGroup Index group. [in]
indexOffset Index offset. [in] readLength AoE data length to read. [out] readAoEBuff A pointer to the buffer to which the read AoE data will be filled in. [in] writeLength AoE control data length to write. [in] writeAoEData A pointer to the
data which will be written to AoE. [out] errCode A pointer to an unsigned int type to which the AoE error code from the slave will be filled in if there is any. [in] waitTime An error will be returned if the AoEReadWrite process is not
finished within the specified wait time. [in] sender Use the specified sender info for AoEReadWrite.

## Overload 2

```cpp
ECAPIFUNC AoEReadWrite ( int masterId , int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned int indexGroup , unsigned int indexOffset , unsigned int readLength , unsigned int writeLength , unsigned char *
writeAoEData , EcAoEReadCallBack callbackFunc , unsigned int waitTime , EcAoESender * sender = NULL )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a9a9dba9976feadc3bb1b542675636de2

Read and write AoE data from and to the specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave to which AoE control data will be written. [in] targetNetId Target NetId. [in] targetPort Target port. [in] indexGroup Index group. [in]
indexOffset Index offset. [in] readLength AoE data length to read. [in] writeLength AoE control data length to write. [in] writeAoEData A pointer to the data which will be written to AoE. [in] callbackFunc A pointer to a callback function
which will be called when the process of AoE read and write is done. [in] waitTime An error will be returned if the AoE read and write process is not finished within the specified wait time. [in] sender Use the specified sender info for
AoEReadWrite.

## Overload 3

```cpp
ECAPIFUNC AoEReadWrite ( int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned int indexGroup , unsigned int indexOffset , unsigned int readLength , unsigned char * readAoEBuff , unsigned int writeLength ,
unsigned char * writeAoEData , unsigned int * errCode , unsigned int waitTime = 0 , EcAoESender * sender = NULL )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a97cde565ed0edb4b6cbbdeec5eb3b071

Read and write AoE data from and to the specified slave.

Parameters [in] slaveId ID of the slave to which AoE control data will be written. [in] targetNetId Target NetId. [in] targetPort Target port. [in] indexGroup Index group. [in] indexOffset Index offset. [in] readLength AoE data length to
read. [out] readAoEBuff A pointer to the buffer to which the read AoE data will be filled in. [in] writeLength AoE control data length to write. [in] writeAoEData A pointer to the data which will be written to AoE. [out] errCode A pointer
to an unsigned int type to which the AoE error code from the slave will be filled in if there is any. [in] waitTime An error will be returned if the AoEReadWrite process is not finished within the specified wait time. [in] sender Use the
specified sender info for AoEReadWrite.

## Overload 4

```cpp
ECAPIFUNC AoEReadWrite ( int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned int indexGroup , unsigned int indexOffset , unsigned int readLength , unsigned int writeLength , unsigned char * writeAoEData ,
EcAoEReadCallBack callbackFunc , unsigned int waitTime , EcAoESender * sender = NULL )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a2b6ca57361792aeff894d02d1f1f4b7b

Read and write AoE data from and to the specified slave.

Parameters [in] slaveId ID of the slave to which AoE control data will be written. [in] targetNetId Target NetId. [in] targetPort Target port. [in] indexGroup Index group. [in] indexOffset Index offset. [in] readLength AoE data length to
read. [in] writeLength AoE control data length to write. [in] writeAoEData A pointer to the data which will be written to AoE. [in] callbackFunc A pointer to a callback function which will be called when the process of AoE read and write is
done. [in] waitTime An error will be returned if the AoE read and write process is not finished within the specified wait time. [in] sender Use the specified sender info for AoEReadWrite.
