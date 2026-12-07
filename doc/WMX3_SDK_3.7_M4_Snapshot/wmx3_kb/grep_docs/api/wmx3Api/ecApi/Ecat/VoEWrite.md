# wmx3Api::ecApi::Ecat::VoEWrite

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::VoEWrite
- VoEWrite
- wmx3Api::ecApi::Ecat
- ECAPIFUNC VoEWrite(int slaveId, unsigned int vendorId, unsigned short vendorType, unsigned int dataSize, unsigned char* writeVoEData, unsigned int waitTime = 0)
- ECAPIFUNC VoEWrite(int masterId, int slaveId, unsigned int vendorId, unsigned short vendorType, unsigned int dataSize, unsigned char* writeVoEData, unsigned int waitTime = 0)
- ECAPIFUNC VoEWrite(int slaveId, unsigned int vendorId, unsigned short vendorType, unsigned int dataSize, unsigned char* writeVoEData, EcVoEWriteCallBack callbackFunc, unsigned int waitTime)
- ECAPIFUNC VoEWrite(int masterId, int slaveId, unsigned int vendorId, unsigned short vendorType, unsigned int dataSize, unsigned char* writeVoEData, EcVoEWriteCallBack callbackFunc, unsigned int waitTime)

## Signatures

```cpp
ECAPIFUNC VoEWrite ( int slaveId , unsigned int vendorId , unsigned short vendorType , unsigned int dataSize , unsigned char * writeVoEData , unsigned int waitTime = 0 )
```

```cpp
ECAPIFUNC VoEWrite ( int masterId , int slaveId , unsigned int vendorId , unsigned short vendorType , unsigned int dataSize , unsigned char * writeVoEData , unsigned int waitTime = 0 )
```

```cpp
ECAPIFUNC VoEWrite ( int slaveId , unsigned int vendorId , unsigned short vendorType , unsigned int dataSize , unsigned char * writeVoEData , EcVoEWriteCallBack callbackFunc , unsigned int waitTime )
```

```cpp
ECAPIFUNC VoEWrite ( int masterId , int slaveId , unsigned int vendorId , unsigned short vendorType , unsigned int dataSize , unsigned char * writeVoEData , EcVoEWriteCallBack callbackFunc , unsigned int waitTime )
```

## Overload 1

```cpp
ECAPIFUNC VoEWrite ( int masterId , int slaveId , unsigned int vendorId , unsigned short vendorType , unsigned int dataSize , unsigned char * writeVoEData , EcVoEWriteCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a0b51929cb039bdbd996ae98ef6063a73

Write VoE data to the specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave to which VoE data will be written. [in] vendorId Write vendor ID. [in] vendorType Write vendor type. [in] dataSize Size of the VoE data to
be written. [in] writeVoEData A pointer to the data which will be written to VoE. [in] callbackFunc A pointer to a callback function which will be called when the process of VoE write is done. [in] waitTime An error will be returned if the
VoE write process is not finished within the specified wait time.

## Overload 2

```cpp
ECAPIFUNC VoEWrite ( int masterId , int slaveId , unsigned int vendorId , unsigned short vendorType , unsigned int dataSize , unsigned char * writeVoEData , unsigned int waitTime = 0 )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a94d49caa6df54a24dd214c20f1313dd1

Write VoE data to the specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave to which VoE data will be written. [in] vendorId Write vendor ID. [in] vendorType Write vendor type. [in] dataSize Size of the VoE data to
be written. [in] writeVoEData A pointer to the data which will be written to VoE. [in] waitTime An error will be returned if the VoE write process is not finished within the specified wait time.

## Overload 3

```cpp
ECAPIFUNC VoEWrite ( int slaveId , unsigned int vendorId , unsigned short vendorType , unsigned int dataSize , unsigned char * writeVoEData , EcVoEWriteCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a6c348f03abeb4074bb1bb88d01363788

Write VoE data to the specified slave.

Parameters [in] slaveId ID of the slave to which VoE data will be written. [in] vendorId Write vendor ID. [in] vendorType Write vendor type. [in] dataSize Size of the VoE data to be written. [in] writeVoEData A pointer to the data which
will be written to VoE. [in] callbackFunc A pointer to a callback function which will be called when the process of VoE write is done. [in] waitTime An error will be returned if the VoE write process is not finished within the specified
wait time.

## Overload 4

```cpp
ECAPIFUNC VoEWrite ( int slaveId , unsigned int vendorId , unsigned short vendorType , unsigned int dataSize , unsigned char * writeVoEData , unsigned int waitTime = 0 )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a810d3bb77e7fcdc250850a4cbf6fe4d1

Write VoE data to the specified slave.

Parameters [in] slaveId ID of the slave to which VoE data will be written. [in] vendorId Write vendor ID. [in] vendorType Write vendor type. [in] dataSize Size of the VoE data to be written. [in] writeVoEData A pointer to the data which
will be written to VoE. [in] waitTime An error will be returned if the VoE write process is not finished within the specified wait time.
