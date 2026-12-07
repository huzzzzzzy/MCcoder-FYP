# wmx3Api::ecApi::Ecat::FoEWrite

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::FoEWrite
- FoEWrite
- wmx3Api::ecApi::Ecat
- ECAPIFUNC FoEWrite(int slaveId, wchar_t* filePath, char* fileName, unsigned int password, unsigned int* errCode)
- ECAPIFUNC FoEWrite(int masterId, int slaveId, wchar_t* filePath, char* fileName, unsigned int password, unsigned int* errCode)
- ECAPIFUNC FoEWrite(int slaveId, wchar_t* filePath, char* fileName, unsigned int password, EcFoEWriteCallBack callbackFunc, unsigned int waitTime)
- ECAPIFUNC FoEWrite(int masterId, int slaveId, wchar_t* filePath, char* fileName, unsigned int password, EcFoEWriteCallBack callbackFunc, unsigned int waitTime)
- ECAPIFUNC FoEWrite(int slaveId, char* filePath, char* fileName, unsigned int password, unsigned int* errCode)
- ECAPIFUNC FoEWrite(int masterId, int slaveId, char* filePath, char* fileName, unsigned int password, unsigned int* errCode)
- ECAPIFUNC FoEWrite(int slaveId, char* filePath, char* fileName, unsigned int password, EcFoEWriteCallBack callbackFunc, unsigned int waitTime)
- ECAPIFUNC FoEWrite(int masterId, int slaveId, char* filePath, char* fileName, unsigned int password, EcFoEWriteCallBack callbackFunc, unsigned int waitTime)

## Signatures

```cpp
ECAPIFUNC FoEWrite ( int slaveId , wchar_t * filePath , char * fileName , unsigned int password , unsigned int * errCode )
```

```cpp
ECAPIFUNC FoEWrite ( int masterId , int slaveId , wchar_t * filePath , char * fileName , unsigned int password , unsigned int * errCode )
```

```cpp
ECAPIFUNC FoEWrite ( int slaveId , wchar_t * filePath , char * fileName , unsigned int password , EcFoEWriteCallBack callbackFunc , unsigned int waitTime )
```

```cpp
ECAPIFUNC FoEWrite ( int masterId , int slaveId , wchar_t * filePath , char * fileName , unsigned int password , EcFoEWriteCallBack callbackFunc , unsigned int waitTime )
```

```cpp
ECAPIFUNC FoEWrite ( int slaveId , char * filePath , char * fileName , unsigned int password , unsigned int * errCode )
```

```cpp
ECAPIFUNC FoEWrite ( int masterId , int slaveId , char * filePath , char * fileName , unsigned int password , unsigned int * errCode )
```

```cpp
ECAPIFUNC FoEWrite ( int slaveId , char * filePath , char * fileName , unsigned int password , EcFoEWriteCallBack callbackFunc , unsigned int waitTime )
```

```cpp
ECAPIFUNC FoEWrite ( int masterId , int slaveId , char * filePath , char * fileName , unsigned int password , EcFoEWriteCallBack callbackFunc , unsigned int waitTime )
```

## Overload 1

```cpp
ECAPIFUNC FoEWrite ( int masterId , int slaveId , char * filePath , char * fileName , unsigned int password , EcFoEWriteCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a0ba8c523dd2d1decb4bc7a307f72a8e8

Write FoE data to the specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave to which FoE data will be written. [in] filePath FoE file path. [in] fileName FoE file name. [in] password FoE password. [in] callbackFunc
A pointer to a callback function which will be called when the process of FoE write is done. [in] waitTime An error will be returned if the FoE write process is not finished within the specified wait time.

## Overload 2

```cpp
ECAPIFUNC FoEWrite ( int masterId , int slaveId , char * filePath , char * fileName , unsigned int password , unsigned int * errCode )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a03f2a4b0a00a3df2df30c4cb2a2bdee9

Write FoE data to the specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave to which FoE data will be written. [in] filePath FoE file path. [in] fileName FoE file name. [in] password FoE password. [out] errCode A
pointer to an unsigned int type to which the FoE error code from the slave will be filled in if there is any.

## Overload 3

```cpp
ECAPIFUNC FoEWrite ( int masterId , int slaveId , wchar_t * filePath , char * fileName , unsigned int password , EcFoEWriteCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a21f71de3d16b3d8aaa723ee902451e95

Write FoE data to the specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave to which FoE data will be written. [in] filePath FoE file path. [in] fileName FoE file name. [in] password FoE password. [in] callbackFunc
A pointer to a callback function which will be called when the process of FoE write is done. [in] waitTime An error will be returned if the FoE write process is not finished within the specified wait time.

Remarks

This function is a variation of FoEWrite(int masterId, int slaveId, char* filePath, char* fileName, unsigned int password, EcFoEWriteCallBack callbackFunc, unsigned int waitTime) that accepts a wchar_t file path. Use this function when
using Unicode character sets.

## Overload 4

```cpp
ECAPIFUNC FoEWrite ( int masterId , int slaveId , wchar_t * filePath , char * fileName , unsigned int password , unsigned int * errCode )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#adbf69f840692379884b8a19a2b8bd1e8

Write FoE data to the specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave to which FoE data will be written. [in] filePath FoE file path. [in] fileName FoE file name. [in] password FoE password. [out] errCode A
pointer to an unsigned int type to which the FoE error code from the slave will be filled in if there is any.

Remarks

This function is a variation of FoEWrite(int masterId, int slaveId, char* filePath, char* fileName, unsigned int password, unsigned int* errCode) that accepts a wchar_t file path. Use this function when using Unicode character sets.

## Overload 5

```cpp
ECAPIFUNC FoEWrite ( int slaveId , char * filePath , char * fileName , unsigned int password , EcFoEWriteCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a57be1914815963ae0db1024b9a730903

Write FoE data to the specified slave.

Parameters [in] slaveId ID of the slave to which FoE data will be written. [in] filePath FoE file path. [in] fileName FoE file name. [in] password FoE password. [in] callbackFunc A pointer to a callback function which will be called when
the process of FoE write is done. [in] waitTime An error will be returned if the FoE write process is not finished within the specified wait time.

## Overload 6

```cpp
ECAPIFUNC FoEWrite ( int slaveId , char * filePath , char * fileName , unsigned int password , unsigned int * errCode )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#af625c9ee2ca34d1d803f43934949267e

Write FoE data to the specified slave.

Parameters [in] slaveId ID of the slave to which FoE data will be written. [in] filePath FoE file path. [in] fileName FoE file name. [in] password FoE password. [out] errCode A pointer to an unsigned int type to which the FoE error code
from the slave will be filled in if there is any.

## Overload 7

```cpp
ECAPIFUNC FoEWrite ( int slaveId , wchar_t * filePath , char * fileName , unsigned int password , EcFoEWriteCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a540883626eab2278021021d4b223a2ed

Write FoE data to the specified slave.

Parameters [in] slaveId ID of the slave to which FoE data will be written. [in] filePath FoE file path. [in] fileName FoE file name. [in] password FoE password. [in] callbackFunc A pointer to a callback function which will be called when
the process of FoE write is done. [in] waitTime An error will be returned if the FoE write process is not finished within the specified wait time.

Remarks

This function is a variation of FoEWrite(int slaveId, char* filePath, char* fileName, unsigned int password, EcFoEWriteCallBack callbackFunc, unsigned int waitTime) that accepts a wchar_t file path. Use this function when using Unicode
character sets.

## Overload 8

```cpp
ECAPIFUNC FoEWrite ( int slaveId , wchar_t * filePath , char * fileName , unsigned int password , unsigned int * errCode )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#abce4f5f68a3303e5493aaa95a626e6d7

Write FoE data to the specified slave.

Parameters [in] slaveId ID of the slave to which FoE data will be written. [in] filePath FoE file path. [in] fileName FoE file name. [in] password FoE password. [out] errCode A pointer to an unsigned int type to which the FoE error code
from the slave will be filled in if there is any.

Remarks

This function is a variation of FoEWrite(int slaveId, char* filePath, char* fileName, unsigned int password, unsigned int* errCode) that accepts a wchar_t file path. Use this function when using Unicode character sets.
