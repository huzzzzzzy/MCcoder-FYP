# wmx3Api::ecApi::Ecat::GetEniFilePath

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::GetEniFilePath
- GetEniFilePath
- wmx3Api::ecApi::Ecat

## Signatures

```cpp
ECAPIFUNC GetEniFilePath ( int slaveId , char * path , int len )
```

```cpp
ECAPIFUNC GetEniFilePath ( int slaveId , wchar_t * path , int len )
```

```cpp
ECAPIFUNC GetEniFilePath ( int masterId , int slaveId , char * path , int len )
```

```cpp
ECAPIFUNC GetEniFilePath ( int masterId , int slaveId , wchar_t * path , int len )
```

## Overload 1

```cpp
ECAPIFUNC GetEniFilePath ( int masterId , int slaveId , char * path , int len )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a216ae49cc9ca8fa4bd16c5de557935c8

Get the ENI file path for specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave whose ENI file path will be get. [out] path Buffer used to retrieve the eni file path in char type string. [in] len Length of the buffer.

Remarks

Retriver the eni file path of specified slave of specified master. Eni file path can be retrieved after scanning network or starting communication.

## Overload 2

```cpp
ECAPIFUNC GetEniFilePath ( int masterId , int slaveId , wchar_t * path , int len )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a6280a06c3d6db2374463dfc7b85cafe5

Get the ENI file path for specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave whose ENI file path will be get. [out] path Buffer used to retrieve the eni file path in unicode type string. [in] len Length of the
buffer.

Remarks

This function is a variation of GetEniFilePath(int masterId, int slaveId, char* path, int len) that retrieve a wchar_t file path. Use this function when using Unicode character sets.

## Overload 3

```cpp
ECAPIFUNC GetEniFilePath ( int slaveId , char * path , int len )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a8edc66857cbf59cef76508b0b65ab50a

Get the ENI file path for specified slave.

Parameters [in] slaveId ID of the slave whose ENI file path will be get. [out] path Buffer used to retrieve the eni file path in char type string. [in] len Length of the buffer.

Remarks

Retriver the eni file path of specified slave. Eni file path can be retrieved after scanning network or starting communication.

## Overload 4

```cpp
ECAPIFUNC GetEniFilePath ( int slaveId , wchar_t * path , int len )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a61b72f1187690256147398200b488ea7

Get the ENI file path for specified slave.

Parameters [in] slaveId ID of the slave whose ENI file path will be get. [out] path Buffer used to retrieve the eni file path in unicode type string. [in] len Length of the buffer.

Remarks

This function is a variation of GetEniFilePath(int slaveId, char* path, int len) that retrieve a wchar_t file path. Use this function when using Unicode character sets.
