# wmx3Api::ecApi::Ecat::AoEWriteControl

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::AoEWriteControl
- AoEWriteControl
- wmx3Api::ecApi::Ecat
- ECAPIFUNC AoEWriteControl(int slaveId, unsigned char targetNetId[6], unsigned short targetPort, unsigned short aoeState, unsigned short deviceState, unsigned int writeLength, unsigned char* writeAoEData, unsigned int* errCode, unsigned
  int waitTime = 0, EcAoESender* sender = NULL)
- ECAPIFUNC AoEWriteControl(int masterId, int slaveId, unsigned char targetNetId[6], unsigned short targetPort, unsigned short aoeState, unsigned short deviceState, unsigned int writeLength, unsigned char* writeAoEData, unsigned int*
  errCode, unsigned int waitTime = 0, EcAoESender* sender = NULL)
- ECAPIFUNC AoEWriteControl(int slaveId, unsigned char targetNetId[6], unsigned short targetPort, unsigned short aoeState, unsigned short deviceState, unsigned int writeLength, unsigned char* writeAoEData, EcAoEWriteControlCallBack
  callbackFunc, unsigned int waitTime, EcAoESender* sender = NULL)
- ECAPIFUNC AoEWriteControl(int masterId, int slaveId, unsigned char targetNetId[6], unsigned short targetPort, unsigned short aoeState, unsigned short deviceState, unsigned int writeLength, unsigned char* writeAoEData,
  EcAoEWriteControlCallBack callbackFunc, unsigned int waitTime, EcAoESender* sender = NULL)

## Signatures

```cpp
ECAPIFUNC AoEWriteControl ( int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned short aoeState , unsigned short deviceState , unsigned int writeLength , unsigned char * writeAoEData , unsigned int * errCode ,
unsigned int waitTime = 0 , EcAoESender * sender = NULL )
```

```cpp
ECAPIFUNC AoEWriteControl ( int masterId , int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned short aoeState , unsigned short deviceState , unsigned int writeLength , unsigned char * writeAoEData , unsigned
int * errCode , unsigned int waitTime = 0 , EcAoESender * sender = NULL )
```

```cpp
ECAPIFUNC AoEWriteControl ( int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned short aoeState , unsigned short deviceState , unsigned int writeLength , unsigned char * writeAoEData , EcAoEWriteControlCallBack
callbackFunc , unsigned int waitTime , EcAoESender * sender = NULL )
```

```cpp
ECAPIFUNC AoEWriteControl ( int masterId , int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned short aoeState , unsigned short deviceState , unsigned int writeLength , unsigned char * writeAoEData ,
EcAoEWriteControlCallBack callbackFunc , unsigned int waitTime , EcAoESender * sender = NULL )
```

## Overload 1

```cpp
ECAPIFUNC AoEWriteControl ( int masterId , int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned short aoeState , unsigned short deviceState , unsigned int writeLength , unsigned char * writeAoEData ,
EcAoEWriteControlCallBack callbackFunc , unsigned int waitTime , EcAoESender * sender = NULL )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#acac14080a4ce7c304dd38061a0623770

Write AoE control data to the specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave to which AoE control data will be written. [in] targetNetId Target NetId. [in] targetPort Target port. [in] aoeState AoE state. [in]
deviceState Device state. [in] writeLength AoE control data length to write. [in] writeAoEData A pointer to the data which will be written to AoE. [in] callbackFunc A pointer to a callback function which will be called when the process of
AoE control data write is done. [in] waitTime An error will be returned if the AoE control data write process is not finished within the specified wait time. [in] sender Use the specified sender info for AoEWriteControl.

## Overload 2

```cpp
ECAPIFUNC AoEWriteControl ( int masterId , int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned short aoeState , unsigned short deviceState , unsigned int writeLength , unsigned char * writeAoEData , unsigned
int * errCode , unsigned int waitTime = 0 , EcAoESender * sender = NULL )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a48715189749a5e895ca10465f5c22321

Write AoE control data to the specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave to which AoE control data will be written. [in] targetNetId Target NetId. [in] targetPort Target port. [in] aoeState AoE state. [in]
deviceState Device state. [in] writeLength AoE control data length to write. [in] writeAoEData A pointer to the data which will be written to AoE. [out] errCode A pointer to an unsigned int type to which the AoE error code from the slave
will be filled in if there is any. [in] waitTime An error will be returned if the AoEWriteControl process is not finished within the specified wait time. [in] sender Use the specified sender info for AoEWriteControl.

## Overload 3

```cpp
ECAPIFUNC AoEWriteControl ( int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned short aoeState , unsigned short deviceState , unsigned int writeLength , unsigned char * writeAoEData , EcAoEWriteControlCallBack
callbackFunc , unsigned int waitTime , EcAoESender * sender = NULL )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a62c76dc9498108f8f6db46d1455c9283

Write AoE control data to the specified slave.

Parameters [in] slaveId ID of the slave to which AoE control data will be written. [in] targetNetId Target NetId. [in] targetPort Target port. [in] aoeState AoE state. [in] deviceState Device state. [in] writeLength AoE control data length
to write. [in] writeAoEData A pointer to the data which will be written to AoE. [in] callbackFunc A pointer to a callback function which will be called when the process of AoE control data write is done. [in] waitTime An error will be
returned if the AoE control data write process is not finished within the specified wait time. [in] sender Use the specified sender info for AoEWriteControl.

## Overload 4

```cpp
ECAPIFUNC AoEWriteControl ( int slaveId , unsigned char targetNetId [6], unsigned short targetPort , unsigned short aoeState , unsigned short deviceState , unsigned int writeLength , unsigned char * writeAoEData , unsigned int * errCode ,
unsigned int waitTime = 0 , EcAoESender * sender = NULL )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a4db1afd22e5e1ee0003102e7da5fdb1e

Write AoE control data to the specified slave.

Parameters [in] slaveId ID of the slave to which AoE control data will be written. [in] targetNetId Target NetId. [in] targetPort Target port. [in] aoeState AoE state. [in] deviceState Device state. [in] writeLength AoE control data length
to write. [in] writeAoEData A pointer to the data which will be written to AoE. [out] errCode A pointer to an unsigned int type to which the AoE error code from the slave will be filled in if there is any. [in] waitTime An error will be
returned if the AoEWriteControl process is not finished within the specified wait time. [in] sender Use the specified sender info for AoEWriteControl.
