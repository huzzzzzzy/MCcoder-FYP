# wmx3Api::ecApi::Ecat::FoERead

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::FoERead
- FoERead
- wmx3Api::ecApi::Ecat
- ECAPIFUNC FoERead(int slaveId, wchar_t* filePath, char* fileName, unsigned int password, unsigned int* errCode)
- ECAPIFUNC FoERead(int masterId, int slaveId, wchar_t* filePath, char* fileName, unsigned int password, unsigned int* errCode)
- ECAPIFUNC FoERead(int slaveId, wchar_t* filePath, char* fileName, unsigned int password, EcFoEReadCallBack callbackFunc, unsigned int waitTime)
- ECAPIFUNC FoERead(int masterId, int slaveId, wchar_t* filePath, char* fileName, unsigned int password, EcFoEReadCallBack callbackFunc, unsigned int waitTime)
- ECAPIFUNC FoERead(int slaveId, char* filePath, char* fileName, unsigned int password, unsigned int* errCode)
- ECAPIFUNC FoERead(int masterId, int slaveId, char* filePath, char* fileName, unsigned int password, unsigned int* errCode)
- ECAPIFUNC FoERead(int slaveId, char* filePath, char* fileName, unsigned int password, EcFoEReadCallBack callbackFunc, unsigned int waitTime)
- ECAPIFUNC FoERead(int masterId, int slaveId, char* filePath, char* fileName, unsigned int password, EcFoEReadCallBack callbackFunc, unsigned int waitTime)

## Signatures

```cpp
ECAPIFUNC FoERead ( int slaveId , wchar_t * filePath , char * fileName , unsigned int password , unsigned int * errCode )
```

```cpp
ECAPIFUNC FoERead ( int masterId , int slaveId , wchar_t * filePath , char * fileName , unsigned int password , unsigned int * errCode )
```

```cpp
ECAPIFUNC FoERead ( int slaveId , wchar_t * filePath , char * fileName , unsigned int password , EcFoEReadCallBack callbackFunc , unsigned int waitTime )
```

```cpp
ECAPIFUNC FoERead ( int masterId , int slaveId , wchar_t * filePath , char * fileName , unsigned int password , EcFoEReadCallBack callbackFunc , unsigned int waitTime )
```

```cpp
ECAPIFUNC FoERead ( int slaveId , char * filePath , char * fileName , unsigned int password , unsigned int * errCode )
```

```cpp
ECAPIFUNC FoERead ( int masterId , int slaveId , char * filePath , char * fileName , unsigned int password , unsigned int * errCode )
```

```cpp
ECAPIFUNC FoERead ( int slaveId , char * filePath , char * fileName , unsigned int password , EcFoEReadCallBack callbackFunc , unsigned int waitTime )
```

```cpp
ECAPIFUNC FoERead ( int masterId , int slaveId , char * filePath , char * fileName , unsigned int password , EcFoEReadCallBack callbackFunc , unsigned int waitTime )
```

## Overload 1

```cpp
ECAPIFUNC FoERead ( int masterId , int slaveId , char * filePath , char * fileName , unsigned int password , EcFoEReadCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#ad819326dd180216a2144cad6557807bf

Read FoE data from the specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave from which FoE data will be read. [in] filePath FoE file path. [in] fileName FoE file name. [in] password FoE password. [in] callbackFunc A
pointer to a callback function which will be called when the process of FoE read is done. [in] waitTime An error will be returned if the FoE read process is not finished within the specified wait time.

## Overload 2

```cpp
ECAPIFUNC FoERead ( int masterId , int slaveId , char * filePath , char * fileName , unsigned int password , unsigned int * errCode )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#abf2ff2d074379730a8bd2cbdc674175a

Read FoE data from the specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave from which FoE data will be read. [in] filePath FoE file path. [in] fileName FoE file name. [in] password FoE password. [out] errCode A
pointer to an unsigned int type to which the FoE error code from the slave will be filled in if there is any.

## Overload 3

```cpp
ECAPIFUNC FoERead ( int masterId , int slaveId , wchar_t * filePath , char * fileName , unsigned int password , EcFoEReadCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#aa2ab3c14a67e98d37fbbbd3d55db88eb

Read FoE data from the specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave from which FoE data will be read. [in] filePath FoE file path. [in] fileName FoE file name. [in] password FoE password. [in] callbackFunc A
pointer to a callback function which will be called when the process of FoE read is done. [in] waitTime An error will be returned if the FoE read process is not finished within the specified wait time.

Remarks

This function is a variation of FoERead(int masterId, int slaveId, char* filePath, char* fileName, unsigned int password, EcFoEReadCallBack callbackFunc, unsigned int waitTime) that accepts a wchar_t file path. Use this function when using
Unicode character sets.

## Overload 4

```cpp
ECAPIFUNC FoERead ( int masterId , int slaveId , wchar_t * filePath , char * fileName , unsigned int password , unsigned int * errCode )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a570c46fff3b3779dcd44ff93be20e878

Read FoE data from the specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave from which FoE data will be read. [in] filePath FoE file path. [in] fileName FoE file name. [in] password FoE password. [out] errCode A
pointer to an unsigned int type to which the FoE error code from the slave will be filled in if there is any.

Remarks

This function is a variation of FoERead(int masterId, int slaveId, char* filePath, char* fileName, unsigned int password, unsigned int* errCode) that accepts a wchar_t file path. Use this function when using Unicode character sets.

## Overload 5

```cpp
ECAPIFUNC FoERead ( int slaveId , char * filePath , char * fileName , unsigned int password , EcFoEReadCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#aa296fc2a4a00d2b21b8910b2537afcec

Read FoE data from the specified slave.

Parameters [in] slaveId ID of the slave from which FoE data will be read. [in] filePath FoE file path. [in] fileName FoE file name. [in] password FoE password. [in] callbackFunc A pointer to a callback function which will be called when the
process of FoE read is done. [in] waitTime An error will be returned if the FoE read process is not finished within the specified wait time.

## Overload 6

```cpp
ECAPIFUNC FoERead ( int slaveId , char * filePath , char * fileName , unsigned int password , unsigned int * errCode )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a13c38c90279e07c80982556d507cbca3

Read FoE data from the specified slave.

Parameters [in] slaveId ID of the slave from which FoE data will be read. [in] filePath FoE file path. [in] fileName FoE file name. [in] password FoE password. [out] errCode A pointer to an unsigned int type to which the FoE error code from
the slave will be filled in if there is any.

## Overload 7

```cpp
ECAPIFUNC FoERead ( int slaveId , wchar_t * filePath , char * fileName , unsigned int password , EcFoEReadCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a1ebb5d54370c9b22bfa15d6cd4bb19a6

Read FoE data from the specified slave.

Parameters [in] slaveId ID of the slave from which FoE data will be read. [in] filePath FoE file path. [in] fileName FoE file name. [in] password FoE password. [in] callbackFunc A pointer to a callback function which will be called when the
process of FoE read is done. [in] waitTime An error will be returned if the FoE read process is not finished within the specified wait time.

Remarks

This function is a variation of FoERead(int slaveId, char* filePath, char* fileName, unsigned int password, EcFoEReadCallBack callbackFunc, unsigned int waitTime) that accepts a wchar_t file path. Use this function when using Unicode
character sets.

## Overload 8

```cpp
ECAPIFUNC FoERead ( int slaveId , wchar_t * filePath , char * fileName , unsigned int password , unsigned int * errCode )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a463f351ebea80dfb98dab9ddda2f3a28

Read FoE data from the specified slave.

Parameters [in] slaveId ID of the slave from which FoE data will be read. [in] filePath FoE file path. [in] fileName FoE file name. [in] password FoE password. [out] errCode A pointer to an unsigned int type to which the FoE error code from
the slave will be filled in if there is any.

Remarks

This function is a variation of FoERead(int slaveId, char* filePath, char* fileName, unsigned int password, unsigned int* errCode) that accepts a wchar_t file path. Use this function when using Unicode character sets.
