# wmx3Api::ecApi::Ecat::VoERead

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::VoERead
- VoERead
- wmx3Api::ecApi::Ecat
- ECAPIFUNC VoERead(int slaveId, unsigned int* vendorId, unsigned short* vendorType, unsigned int buffSize, unsigned char* readVoEBuffer, unsigned int* actualSize, unsigned int waitTime = 0)
- ECAPIFUNC VoERead(int masterId, int slaveId, unsigned int* vendorId, unsigned short* vendorType, unsigned int buffSize, unsigned char* readVoEBuffer, unsigned int* actualSize, unsigned int waitTime = 0)
- ECAPIFUNC VoERead(int slaveId, EcVoEReadCallBack callbackFunc, unsigned int waitTime)
- ECAPIFUNC VoERead(int masterId, int slaveId, EcVoEReadCallBack callbackFunc, unsigned int waitTime)

## Signatures

```cpp
ECAPIFUNC VoERead ( int slaveId , unsigned int * vendorId , unsigned short * vendorType , unsigned int buffSize , unsigned char * readVoEBuffer , unsigned int * actualSize , unsigned int waitTime = 0 )
```

```cpp
ECAPIFUNC VoERead ( int masterId , int slaveId , unsigned int * vendorId , unsigned short * vendorType , unsigned int buffSize , unsigned char * readVoEBuffer , unsigned int * actualSize , unsigned int waitTime = 0 )
```

```cpp
ECAPIFUNC VoERead ( int slaveId , EcVoEReadCallBack callbackFunc , unsigned int waitTime )
```

```cpp
ECAPIFUNC VoERead ( int masterId , int slaveId , EcVoEReadCallBack callbackFunc , unsigned int waitTime )
```

## Overload 1

```cpp
ECAPIFUNC VoERead ( int masterId , int slaveId , EcVoEReadCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a667897d2ffbd0a7f26c9810c647bc32b

Read VoE data from the specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave from which VoE data will be read. [in] callbackFunc A pointer to a callback function which will be called when the process of VoE read is
done. [in] waitTime An error will be returned if the VoE read process is not finished within the specified wait time.

## Overload 2

```cpp
ECAPIFUNC VoERead ( int masterId , int slaveId , unsigned int * vendorId , unsigned short * vendorType , unsigned int buffSize , unsigned char * readVoEBuffer , unsigned int * actualSize , unsigned int waitTime = 0 )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a5e5de21704edb9b979a13e2c61e34351

Read VoE data from the specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave from which VoE data will be read. [out] vendorId Read vendor ID. [out] vendorType Read vendor type. [in] buffSize Size of the buffer that
is filled in with the read VoE data. [out] readVoEBuffer A pointer to an unsigned int type to which the actually read VoE data size will be filled in. [out] actualSize A pointer to an unsigned int type which actually read VoE data size will
be filled in. [in] waitTime An error will be returned if the VoE read process is not finished within the specified wait time.

## Overload 3

```cpp
ECAPIFUNC VoERead ( int slaveId , EcVoEReadCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#aeee6314147a2f99157bd6ccb8efa9a5a

Read VoE data from the specified slave.

Parameters [in] slaveId ID of the slave from which VoE data will be read. [in] callbackFunc A pointer to a callback function which will be called when the process of VoE read is done. [in] waitTime An error will be returned if the VoE read
process is not finished within the specified wait time.

## Overload 4

```cpp
ECAPIFUNC VoERead ( int slaveId , unsigned int * vendorId , unsigned short * vendorType , unsigned int buffSize , unsigned char * readVoEBuffer , unsigned int * actualSize , unsigned int waitTime = 0 )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a9252f1e61598e56dc6a870390b5093ae

Read VoE data from the specified slave.

Parameters [in] slaveId ID of the slave from which VoE data will be read. [out] vendorId Read vendor ID. [out] vendorType Read vendor type. [in] buffSize Size of the buffer that is filled in with the read VoE data. [out] readVoEBuffer A
pointer to an unsigned int type to which the actually read VoE data size will be filled in. [out] actualSize A pointer to an unsigned int type which actually read VoE data size will be filled in. [in] waitTime An error will be returned if
the VoE read process is not finished within the specified wait time.
