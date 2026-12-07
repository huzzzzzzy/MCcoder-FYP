# wmx3Api::ecApi::Ecat::SIIWrite

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::SIIWrite
- SIIWrite
- wmx3Api::ecApi::Ecat
- ECAPIFUNC SIIWrite(int slaveId, int siiAddr, int len, unsigned char* data, bool checkSum = false)
- ECAPIFUNC SIIWrite(int masterId, int slaveId, int siiAddr, int len, unsigned char* data, bool checkSum = false)
- ECAPIFUNC SIIWrite(int slaveId, int siiAddr, int len, unsigned char* data, EcSIIWriteCallBack callbackFunc, unsigned int waitTime, bool checkSum = false)
- ECAPIFUNC SIIWrite(int masterId, int slaveId, int siiAddr, int len, unsigned char* data, EcSIIWriteCallBack callbackFunc, unsigned int waitTime, bool checkSum = false)

## Signatures

```cpp
ECAPIFUNC SIIWrite ( int slaveId , int siiAddr , int len , unsigned char * data , bool checkSum = false )
```

```cpp
ECAPIFUNC SIIWrite ( int masterId , int slaveId , int siiAddr , int len , unsigned char * data , bool checkSum = false )
```

```cpp
ECAPIFUNC SIIWrite ( int slaveId , int siiAddr , int len , unsigned char * data , EcSIIWriteCallBack callbackFunc , unsigned int waitTime , bool checkSum = false )
```

```cpp
ECAPIFUNC SIIWrite ( int masterId , int slaveId , int siiAddr , int len , unsigned char * data , EcSIIWriteCallBack callbackFunc , unsigned int waitTime , bool checkSum = false )
```

## Overload 1

```cpp
ECAPIFUNC SIIWrite ( int masterId , int slaveId , int siiAddr , int len , unsigned char * data , EcSIIWriteCallBack callbackFunc , unsigned int waitTime , bool checkSum = false )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#aeac5fe97cc4b8d485a35ce42e02d6528

Write data to the specified slave's SII EEPROM.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave to which SII EEPROM data will be written. [in] siiAddr SII address. [in] len SII data length. [in] data A pointer to the data array
containing the data to be written to SII EEPROM. [in] callbackFunc A pointer to a callback function which will be called when the process of SII EEPROM write is done. [in] waitTime An error will be returned if the SII EEPROM write process
is not finished within the specified wait time. [in] checkSum Also write check sum after SII data write.

## Overload 2

```cpp
ECAPIFUNC SIIWrite ( int masterId , int slaveId , int siiAddr , int len , unsigned char * data , bool checkSum = false )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#ab772b7ef009befa2864e349583995a23

Write data to the specified slave's SII EEPROM.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave to which SII EEPROM data will be written. [in] siiAddr SII address. [in] len SII data length. [in] data A pointer to the data array
containing the data to be written to SII EEPROM. [in] checkSum Also write check sum after SII data write.

## Overload 3

```cpp
ECAPIFUNC SIIWrite ( int slaveId , int siiAddr , int len , unsigned char * data , EcSIIWriteCallBack callbackFunc , unsigned int waitTime , bool checkSum = false )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#ae9d72405ce3b03d9360e0e785b95b684

Write data to the specified slave's SII EEPROM.

Parameters [in] slaveId ID of the slave to which SII EEPROM data will be written. [in] siiAddr SII address. [in] len SII data length. [in] data A pointer to the data array containing the data to be written to SII EEPROM. [in] callbackFunc A
pointer to a callback function which will be called when the process of SII EEPROM write is done. [in] waitTime An error will be returned if the SII EEPROM write process is not finished within the specified wait time. [in] checkSum Also
write check sum after SII data write.

## Overload 4

```cpp
ECAPIFUNC SIIWrite ( int slaveId , int siiAddr , int len , unsigned char * data , bool checkSum = false )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a831668e881055d38a24e3f59c49eac1f

Write data to the specified slave's SII EEPROM.

Parameters [in] slaveId ID of the slave to which SII EEPROM data will be written. [in] siiAddr SII address. [in] len SII data length. [in] data A pointer to the data array containing the data to be written to SII EEPROM. [in] checkSum Also
write check sum after SII data write.
