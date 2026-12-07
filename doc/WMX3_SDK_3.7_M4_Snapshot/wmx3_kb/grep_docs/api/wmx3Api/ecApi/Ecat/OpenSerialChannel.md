# wmx3Api::ecApi::Ecat::OpenSerialChannel

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::OpenSerialChannel
- OpenSerialChannel
- wmx3Api::ecApi::Ecat
- ECAPIFUNC OpenSerialChannel(int slaveId, int chnlId, wchar_t* comName, DCB* dcb, COMMTIMEOUTS* timeout, unsigned int* error = NULL)
- ECAPIFUNC OpenSerialChannel(int masterId, int slaveId, int chnlId, wchar_t* comName, DCB* dcb, COMMTIMEOUTS* timeout, unsigned int* error = NULL)
- ECAPIFUNC OpenSerialChannel(int slaveId, int chnlId, char* comName, DCB* dcb, COMMTIMEOUTS* timeout, unsigned int* error = NULL)
- ECAPIFUNC OpenSerialChannel(int masterId, int slaveId, int chnlId, char* comName, DCB* dcb, COMMTIMEOUTS* timeout, unsigned int* error = NULL)

## Signatures

```cpp
ECAPIFUNC OpenSerialChannel ( int slaveId , int chnlId , wchar_t * comName , DCB * dcb , COMMTIMEOUTS * timeout , unsigned int * error = NULL )
```

```cpp
ECAPIFUNC OpenSerialChannel ( int masterId , int slaveId , int chnlId , wchar_t * comName , DCB * dcb , COMMTIMEOUTS * timeout , unsigned int * error = NULL )
```

```cpp
ECAPIFUNC OpenSerialChannel ( int slaveId , int chnlId , char * comName , DCB * dcb , COMMTIMEOUTS * timeout , unsigned int * error = NULL )
```

```cpp
ECAPIFUNC OpenSerialChannel ( int masterId , int slaveId , int chnlId , char * comName , DCB * dcb , COMMTIMEOUTS * timeout , unsigned int * error = NULL )
```

## Overload 1

```cpp
ECAPIFUNC OpenSerialChannel ( int masterId , int slaveId , int chnlId , char * comName , DCB * dcb , COMMTIMEOUTS * timeout , unsigned int * error = NULL )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a0c970b649aef8c5694cd61cdeabec545

Open a serial channel to the specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave whose serial channel will be opened. [in] chnlId ID of the channel which will be opened. [in] comName The name of the COM port that will be
opened for this channel. [in] dcb Parameters used to open the COM port. [in] timeout Wait timeout for opening the COM port. [out] error A pointer to an unsigned int type to which the error code will be filled in if there is any.

Remarks

This function can only be called from a Windows application, and cannot be called from an RTX application built using the RTX SDK.

When calling this function from the C++ library, the EcApi_Win.lib library must be linked.

## Overload 2

```cpp
ECAPIFUNC OpenSerialChannel ( int masterId , int slaveId , int chnlId , wchar_t * comName , DCB * dcb , COMMTIMEOUTS * timeout , unsigned int * error = NULL )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#ad83ac78a58cc1d2e631cc6a3e5ed3933

Open a serial channel to the specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave whose serial channel will be opened. [in] chnlId ID of the channel which will be opened. [in] comName The name of the COM port that will be
opened for this channel. [in] dcb Parameters used to open the COM port. [in] timeout Wait timeout for opening the COM port. [out] error A pointer to an unsigned int type to which the error code will be filled in if there is any.

Remarks

This function is a variation of OpenSerialChannel(int masterId, int slaveId, int chnlId, char* comName, DCB* dcb, COMMTIMEOUTS* timeout, unsigned int* error) that accepts a wchar_t COM name. Use this function when using Unicode character
sets.

When calling this function from the C++ library, the EcApi_Win.lib library must be linked.

## Overload 3

```cpp
ECAPIFUNC OpenSerialChannel ( int slaveId , int chnlId , char * comName , DCB * dcb , COMMTIMEOUTS * timeout , unsigned int * error = NULL )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a4ad9044a95f8a8cf2de797a8014c2881

Open a serial channel to the specified slave.

Parameters [in] slaveId ID of the slave whose serial channel will be opened. [in] chnlId ID of the channel which will be opened. [in] comName The name of the COM port that will be opened for this channel. [in] dcb Parameters used to open
the COM port. [in] timeout Wait timeout for opening the COM port. [out] error A pointer to an unsigned int type to which error code the will be filled in if there is any.

Remarks

This function can only be called from a Windows application, and cannot be called from an RTX application built using the RTX SDK.

When calling this function from the C++ library, the EcApi_Win.lib library must be linked.

## Overload 4

```cpp
ECAPIFUNC OpenSerialChannel ( int slaveId , int chnlId , wchar_t * comName , DCB * dcb , COMMTIMEOUTS * timeout , unsigned int * error = NULL )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#af1f4ed8300a204a01dd3f3d847c8b977

Open a serial channel to the specified slave.

Parameters [in] slaveId ID of the slave whose serial channel will be opened. [in] chnlId ID of the channel which will be opened. [in] comName The name of the COM port that will be opened for this channel. [in] dcb Parameters used to open
the COM port. [in] timeout Wait timeout for opening the COM port. [out] error A pointer to an unsigned int type to which the error code will be filled in if there is any.

Remarks

This function is a variation of OpenSerialChannel(int slaveId, int chnlId, char* comName, DCB* dcb, COMMTIMEOUTS* timeout, unsigned int* error) that accepts a wchar_t COM name. Use this function when using Unicode character sets.

When calling this function from the C++ library, the EcApi_Win.lib library must be linked.
