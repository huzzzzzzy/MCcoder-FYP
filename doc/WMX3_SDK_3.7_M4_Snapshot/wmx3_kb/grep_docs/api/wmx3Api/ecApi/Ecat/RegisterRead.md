# wmx3Api::ecApi::Ecat::RegisterRead

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::RegisterRead
- RegisterRead
- wmx3Api::ecApi::Ecat
- ECAPIFUNC RegisterRead(int slaveId, int regAddr, int len, unsigned char* buff)
- ECAPIFUNC RegisterRead(int masterId, int slaveId, int regAddr, int len, unsigned char* buff)
- ECAPIFUNC RegisterRead(int slaveId, int regAddr, int len, EcRegisterReadCallBack callbackFunc, unsigned int waitTime)
- ECAPIFUNC RegisterRead(int masterId, int slaveId, int regAddr, int len, EcRegisterReadCallBack callbackFunc, unsigned int waitTime)

## Signatures

```cpp
ECAPIFUNC RegisterRead ( int slaveId , int regAddr , int len , unsigned char * buff )
```

```cpp
ECAPIFUNC RegisterRead ( int masterId , int slaveId , int regAddr , int len , unsigned char * buff )
```

```cpp
ECAPIFUNC RegisterRead ( int slaveId , int regAddr , int len , EcRegisterReadCallBack callbackFunc , unsigned int waitTime )
```

```cpp
ECAPIFUNC RegisterRead ( int masterId , int slaveId , int regAddr , int len , EcRegisterReadCallBack callbackFunc , unsigned int waitTime )
```

## Overload 1

```cpp
ECAPIFUNC RegisterRead ( int masterId , int slaveId , int regAddr , int len , EcRegisterReadCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#ab3560d547adae9d386189f84444acc95

Read data from the specified slave register address.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave whose register data will be read. [in] regAddr Register address. [in] len Data length. [in] callbackFunc A pointer to a callback function
which will be called when the register read process is done. [in] waitTime An error will be returned if the register read process is not finished within the specified wait time.

## Overload 2

```cpp
ECAPIFUNC RegisterRead ( int masterId , int slaveId , int regAddr , int len , unsigned char * buff )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a8cb8866f7711996b9a18779bdc86446c

Read data from the specified slave register address.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave whose register data will be read. [in] regAddr Register address. [in] len Data length. [out] buff A pointer to an array to which read data
will be filled in.

## Overload 3

```cpp
ECAPIFUNC RegisterRead ( int slaveId , int regAddr , int len , EcRegisterReadCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#ad573e325bbfc0215c323e75477e36e4e

Read data from the specified slave register address.

Parameters [in] slaveId ID of the slave whose register data will be read. [in] regAddr Register address. [in] len Data length. [in] callbackFunc A pointer to a callback function which will be called when the register read process is done.
[in] waitTime An error will be returned if the register read process is not finished within the specified wait time.

## Overload 4

```cpp
ECAPIFUNC RegisterRead ( int slaveId , int regAddr , int len , unsigned char * buff )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#ad354040fa7d8ab09b91af43891948691

Read data from the specified slave register address.

Parameters [in] slaveId ID of the slave whose register data will be read. [in] regAddr Register address. [in] len Data length. [out] buff A pointer to an array to which read data will be filled in.
