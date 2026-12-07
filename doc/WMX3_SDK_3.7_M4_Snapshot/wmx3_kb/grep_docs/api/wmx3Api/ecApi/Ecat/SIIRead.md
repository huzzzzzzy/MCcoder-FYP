# wmx3Api::ecApi::Ecat::SIIRead

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::SIIRead
- SIIRead
- wmx3Api::ecApi::Ecat
- ECAPIFUNC SIIRead(int slaveId, int siiAddr, int len, unsigned char* buff)
- ECAPIFUNC SIIRead(int masterId, int slaveId, int siiAddr, int len, unsigned char* buff)
- ECAPIFUNC SIIRead(int slaveId, int siiAddr, int len, EcSIIReadCallBack callbackFunc, unsigned int waitTime)
- ECAPIFUNC SIIRead(int masterId, int slaveId, int siiAddr, int len, EcSIIReadCallBack callbackFunc, unsigned int waitTime)

## Signatures

```cpp
ECAPIFUNC SIIRead ( int slaveId , int siiAddr , int len , unsigned char * buff )
```

```cpp
ECAPIFUNC SIIRead ( int masterId , int slaveId , int siiAddr , int len , unsigned char * buff )
```

```cpp
ECAPIFUNC SIIRead ( int slaveId , int siiAddr , int len , EcSIIReadCallBack callbackFunc , unsigned int waitTime )
```

```cpp
ECAPIFUNC SIIRead ( int masterId , int slaveId , int siiAddr , int len , EcSIIReadCallBack callbackFunc , unsigned int waitTime )
```

## Overload 1

```cpp
ECAPIFUNC SIIRead ( int masterId , int slaveId , int siiAddr , int len , EcSIIReadCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#aac5eefe2ef883283b1cd3e5bb026d817

Read data from the specified slave's SII EEPROM.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave from which SII EEPROM data will be read. [in] siiAddr SII address. [in] len SII data length. [in] callbackFunc A pointer to a callback
function which will be called when the process of SII EEPROM read is done. [in] waitTime An error will be returned if the SII EEPROM read process is not finished within the specified wait time.

## Overload 2

```cpp
ECAPIFUNC SIIRead ( int masterId , int slaveId , int siiAddr , int len , unsigned char * buff )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a21e4f077be1a7742a29d38e46b7e0aca

Read data from the specified slave's SII EEPROM.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave from which SII EEPROM data will be read. [in] siiAddr SII address. [in] len SII data length. [out] buff A pointer to the buffer to which
the read SII EEPROM data will be filled in.

## Overload 3

```cpp
ECAPIFUNC SIIRead ( int slaveId , int siiAddr , int len , EcSIIReadCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a38f2b92cc38469f9fa56df2fe1eb3411

Read data from the specified slave's SII EEPROM.

Parameters [in] slaveId ID of the slave from which SII EEPROM data will be read. [in] siiAddr SII address. [in] len SII data length. [in] callbackFunc A pointer to a callback function which will be called when the process of SII EEPROM read
is done. [in] waitTime An error will be returned if the SII EEPROM read process is not finished within the specified wait time.

## Overload 4

```cpp
ECAPIFUNC SIIRead ( int slaveId , int siiAddr , int len , unsigned char * buff )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#ae1d5bf8612d78851090c2f7a01e3ffff

Read data from the specified slave's SII EEPROM.

Parameters [in] slaveId ID of the slave from which SII EEPROM data will be read. [in] siiAddr SII address. [in] len SII data length. [out] buff A pointer to the buffer to which the read SII EEPROM data will be filled in.
