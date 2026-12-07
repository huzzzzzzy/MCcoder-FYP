# wmx3Api::ecApi::Ecat::SoEWrite

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::SoEWrite
- SoEWrite
- wmx3Api::ecApi::Ecat
- ECAPIFUNC SoEWrite(int slaveId, unsigned char driveNo, unsigned char elementFlags, unsigned short idn, unsigned int dataSize, unsigned char* writeSoEData, unsigned int* errCode, unsigned int waitTime = 0)
- ECAPIFUNC SoEWrite(int masterId, int slaveId, unsigned char driveNo, unsigned char elementFlags, unsigned short idn, unsigned int dataSize, unsigned char* writeSoEData, unsigned int* errCode, unsigned int waitTime = 0)
- ECAPIFUNC SoEWrite(int slaveId, unsigned char driveNo, unsigned char elementFlags, unsigned short idn, unsigned int dataSize, unsigned char* writeSoEData, EcSoEWriteCallBack callbackFunc, unsigned int waitTime)
- ECAPIFUNC SoEWrite(int masterId, int slaveId, unsigned char driveNo, unsigned char elementFlags, unsigned short idn, unsigned int dataSize, unsigned char* writeSoEData, EcSoEWriteCallBack callbackFunc, unsigned int waitTime)

## Signatures

```cpp
ECAPIFUNC SoEWrite ( int slaveId , unsigned char driveNo , unsigned char elementFlags , unsigned short idn , unsigned int dataSize , unsigned char * writeSoEData , unsigned int * errCode , unsigned int waitTime = 0 )
```

```cpp
ECAPIFUNC SoEWrite ( int masterId , int slaveId , unsigned char driveNo , unsigned char elementFlags , unsigned short idn , unsigned int dataSize , unsigned char * writeSoEData , unsigned int * errCode , unsigned int waitTime = 0 )
```

```cpp
ECAPIFUNC SoEWrite ( int slaveId , unsigned char driveNo , unsigned char elementFlags , unsigned short idn , unsigned int dataSize , unsigned char * writeSoEData , EcSoEWriteCallBack callbackFunc , unsigned int waitTime )
```

```cpp
ECAPIFUNC SoEWrite ( int masterId , int slaveId , unsigned char driveNo , unsigned char elementFlags , unsigned short idn , unsigned int dataSize , unsigned char * writeSoEData , EcSoEWriteCallBack callbackFunc , unsigned int waitTime )
```

## Overload 1

```cpp
ECAPIFUNC SoEWrite ( int masterId , int slaveId , unsigned char driveNo , unsigned char elementFlags , unsigned short idn , unsigned int dataSize , unsigned char * writeSoEData , EcSoEWriteCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#aee4032e154a6ba69293f0b944073f1ae

Write SoE data to the specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave to which SoE data will be written. [in] driveNo Drive No. [in] elementFlags Element flags. [in] idn IDN. [in] dataSize Size of the SoE data
to be written. [in] writeSoEData A pointer to the data which will be written to SoE. [in] callbackFunc A pointer to a callback function which will be called when the process of SoE read is done. [in] waitTime An error will be returned if
the SoE read process is not finished within the specified wait time.

## Overload 2

```cpp
ECAPIFUNC SoEWrite ( int masterId , int slaveId , unsigned char driveNo , unsigned char elementFlags , unsigned short idn , unsigned int dataSize , unsigned char * writeSoEData , unsigned int * errCode , unsigned int waitTime = 0 )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a2aefe50cb3fd76fedba53085714c2e4a

Write SoE data to the specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave to which SoE data will be written. [in] driveNo Drive No. [in] elementFlags Element flags. [in] idn IDN. [in] dataSize Size of the SoE data
to be written. [in] writeSoEData A pointer to the data which will be written to SoE. [out] errCode A pointer to an unsigned int type to which the SoE error code from the slave will be filled in if there is any. [in] waitTime An error will
be returned if the SoE write process is not finished within the specified wait time.

## Overload 3

```cpp
ECAPIFUNC SoEWrite ( int slaveId , unsigned char driveNo , unsigned char elementFlags , unsigned short idn , unsigned int dataSize , unsigned char * writeSoEData , EcSoEWriteCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a59f90d668a473890e350e54ea1f35f95

Write SoE data to the specified slave.

Parameters [in] slaveId ID of the slave to which SoE data will be written. [in] driveNo Drive No. [in] elementFlags Element flags. [in] idn IDN. [in] dataSize Size of the SoE data to be written. [in] writeSoEData A pointer to the data which
will be written to SoE. [in] callbackFunc A pointer to a callback function which will be called when the process of SoE read is done. [in] waitTime An error will be returned if the SoE read process is not finished within the specified wait
time.

## Overload 4

```cpp
ECAPIFUNC SoEWrite ( int slaveId , unsigned char driveNo , unsigned char elementFlags , unsigned short idn , unsigned int dataSize , unsigned char * writeSoEData , unsigned int * errCode , unsigned int waitTime = 0 )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a73d0901af69d1006adcf92743702960e

Write SoE data to the specified slave.

Parameters [in] slaveId ID of the slave to which SoE data will be written. [in] driveNo Drive No. [in] elementFlags Element flags. [in] idn IDN. [in] dataSize Size of the SoE data to be written. [in] writeSoEData A pointer to the data which
will be written to SoE. [out] errCode A pointer to an unsigned int type to which the SoE error code from the slave will be filled in if there is any. [in] waitTime An error will be returned if the SoE write process is not finished within
the specified wait time.
