# wmx3Api::ecApi::Ecat::SoERead

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::SoERead
- SoERead
- wmx3Api::ecApi::Ecat
- ECAPIFUNC SoERead(int slaveId, unsigned char driveNo, unsigned char elementFlags, unsigned short idn, unsigned int buffSize, unsigned char* readSoEBuffer, unsigned int* actualSize, unsigned int* errCode, unsigned int waitTime = 0)
- ECAPIFUNC SoERead(int masterId, int slaveId, unsigned char driveNo, unsigned char elementFlags, unsigned short idn, unsigned int buffSize, unsigned char* readSoEBuffer, unsigned int* actualSize, unsigned int* errCode, unsigned int
  waitTime = 0)
- ECAPIFUNC SoERead(int slaveId, unsigned char driveNo, unsigned char elementFlags, unsigned short idn, EcSoEReadCallBack callbackFunc, unsigned int waitTime)
- ECAPIFUNC SoERead(int masterId, int slaveId, unsigned char driveNo, unsigned char elementFlags, unsigned short idn, EcSoEReadCallBack callbackFunc, unsigned int waitTime)

## Signatures

```cpp
ECAPIFUNC SoERead ( int slaveId , unsigned char driveNo , unsigned char elementFlags , unsigned short idn , unsigned int buffSize , unsigned char * readSoEBuffer , unsigned int * actualSize , unsigned int * errCode , unsigned int waitTime =
0 )
```

```cpp
ECAPIFUNC SoERead ( int masterId , int slaveId , unsigned char driveNo , unsigned char elementFlags , unsigned short idn , unsigned int buffSize , unsigned char * readSoEBuffer , unsigned int * actualSize , unsigned int * errCode , unsigned
int waitTime = 0 )
```

```cpp
ECAPIFUNC SoERead ( int slaveId , unsigned char driveNo , unsigned char elementFlags , unsigned short idn , EcSoEReadCallBack callbackFunc , unsigned int waitTime )
```

```cpp
ECAPIFUNC SoERead ( int masterId , int slaveId , unsigned char driveNo , unsigned char elementFlags , unsigned short idn , EcSoEReadCallBack callbackFunc , unsigned int waitTime )
```

## Overload 1

```cpp
ECAPIFUNC SoERead ( int masterId , int slaveId , unsigned char driveNo , unsigned char elementFlags , unsigned short idn , EcSoEReadCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#afb94c34ad816e0826be4105420cb7df3

Read SoE data from the specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave from which SoE data will be read. [in] driveNo Drive No. [in] elementFlags Element flags. [in] idn IDN. [in] callbackFunc A pointer to a
callback function which will be called when the process of SoE read is done. [in] waitTime An error will be returned if the SoE read process is not finished within the specified wait time.

## Overload 2

```cpp
ECAPIFUNC SoERead ( int masterId , int slaveId , unsigned char driveNo , unsigned char elementFlags , unsigned short idn , unsigned int buffSize , unsigned char * readSoEBuffer , unsigned int * actualSize , unsigned int * errCode , unsigned
int waitTime = 0 )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a4b8a14976bab1d27fb0d4587e5be3139

Read SoE data from the specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave from which SoE data will be read. [in] driveNo Drive No. [in] elementFlags Element flags. [in] idn IDN. [in] buffSize Size of the buffer
that is filled in with the read SoE data. [out] readSoEBuffer A pointer to the buffer to which the read SoE data will be filled in. [out] actualSize A pointer to an unsigned int type to which the actually read SoE data size will be filled
in. [out] errCode A pointer to an unsigned int type to which the SoE error code from the slave will be filled in if there is any. [in] waitTime An error will be returned if the SoE read process is not finished within the specified wait
time.

## Overload 3

```cpp
ECAPIFUNC SoERead ( int slaveId , unsigned char driveNo , unsigned char elementFlags , unsigned short idn , EcSoEReadCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#aefe7a766e2495df7233d8bf324fdad02

Read SoE data from the specified slave.

Parameters [in] slaveId ID of the slave from which SoE data will be read. [in] driveNo Drive No. [in] elementFlags Element flags. [in] idn IDN. [in] callbackFunc A pointer to a callback function which will be called when the process of SoE
read is done. [in] waitTime An error will be returned if the SoE read process is not finished within the specified wait time.

## Overload 4

```cpp
ECAPIFUNC SoERead ( int slaveId , unsigned char driveNo , unsigned char elementFlags , unsigned short idn , unsigned int buffSize , unsigned char * readSoEBuffer , unsigned int * actualSize , unsigned int * errCode , unsigned int waitTime =
0 )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a334f3f3b4ece7f44a14912ee99e0396b

Read SoE data from the specified slave.

Parameters [in] slaveId ID of the slave from which SoE data will be read. [in] driveNo Drive No. [in] elementFlags Element flags. [in] idn IDN. [in] buffSize Size of the buffer that is filled in with the read SoE data. [out] readSoEBuffer A
pointer to the buffer to which the read SoE data will be filled in. [out] actualSize A pointer to an unsigned int type to which the actually read SoE data size will be filled in. [out] errCode A pointer to an unsigned int type to which the
SoE error code from the slave will be filled in if there is any. [in] waitTime An error will be returned if the SoE read process is not finished within the specified wait time.
