# wmx3Api::ecApi::Ecat::RegisterWrite

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::RegisterWrite
- RegisterWrite
- wmx3Api::ecApi::Ecat
- ECAPIFUNC RegisterWrite(int slaveId, int regAddr, int len, unsigned char* data)
- ECAPIFUNC RegisterWrite(int masterId, int slaveId, int regAddr, int len, unsigned char* data)
- ECAPIFUNC RegisterWrite(int slaveId, int regAddr, int len, unsigned char* data, EcRegisterWriteCallBack callbackFunc, unsigned int waitTime)
- ECAPIFUNC RegisterWrite(int masterId, int slaveId, int regAddr, int len, unsigned char* data, EcRegisterWriteCallBack callbackFunc, unsigned int waitTime)

## Signatures

```cpp
ECAPIFUNC RegisterWrite ( int slaveId , int regAddr , int len , unsigned char * data )
```

```cpp
ECAPIFUNC RegisterWrite ( int masterId , int slaveId , int regAddr , int len , unsigned char * data )
```

```cpp
ECAPIFUNC RegisterWrite ( int slaveId , int regAddr , int len , unsigned char * data , EcRegisterWriteCallBack callbackFunc , unsigned int waitTime )
```

```cpp
ECAPIFUNC RegisterWrite ( int masterId , int slaveId , int regAddr , int len , unsigned char * data , EcRegisterWriteCallBack callbackFunc , unsigned int waitTime )
```

## Overload 1

```cpp
ECAPIFUNC RegisterWrite ( int masterId , int slaveId , int regAddr , int len , unsigned char * data )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#aa6e8e41de08bb3e64fd5fe44388a72be

Write data to the specified slave register address.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave whose register data will be written. [in] regAddr Register address. [in] len Data length. [in] data Data array containing the data to be
written.

## Overload 2

```cpp
ECAPIFUNC RegisterWrite ( int masterId , int slaveId , int regAddr , int len , unsigned char * data , EcRegisterWriteCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a0675f59b53b7d266866de813389d3ab0

Write data to the specified slave register address.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave whose register data will be written. [in] regAddr Register address. [in] len Data length. [in] data Data array containing the data to be
written. [in] callbackFunc A pointer to a callback function which will be called when the register write process is done. [in] waitTime An error will be returned if the register write process is not finished within the specified wait time.

## Overload 3

```cpp
ECAPIFUNC RegisterWrite ( int slaveId , int regAddr , int len , unsigned char * data )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#aaa9d9a890f92780b34f1849f814d56a2

Write data to the specified slave register address.

Parameters [in] slaveId ID of the slave whose register data will be written. [in] regAddr Register address. [in] len Data length. [in] data Data array containing the data to be written.

## Overload 4

```cpp
ECAPIFUNC RegisterWrite ( int slaveId , int regAddr , int len , unsigned char * data , EcRegisterWriteCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#abfa7ec92b52cb43739a856149ac615b3

Write data to the specified slave register address.

Parameters [in] slaveId ID of the slave whose register data will be written. [in] regAddr Register address. [in] len Data length. [in] data Data array containing the data to be written. [in] callbackFunc A pointer to a callback function
which will be called when the register write process is done. [in] waitTime An error will be returned if the register write process is not finished within the specified wait time.
