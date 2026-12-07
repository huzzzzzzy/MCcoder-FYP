# wmx3Api::ecApi::Ecat::CloseSerialChannel

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::CloseSerialChannel
- CloseSerialChannel
- wmx3Api::ecApi::Ecat
- ECAPIFUNC CloseSerialChannel(int slaveId, int chnlId)
- ECAPIFUNC CloseSerialChannel(int masterId, int slaveId, int chnlId)

## Signatures

```cpp
ECAPIFUNC CloseSerialChannel ( int slaveId , int chnlId )
```

```cpp
ECAPIFUNC CloseSerialChannel ( int masterId , int slaveId , int chnlId )
```

## Overload 1

```cpp
ECAPIFUNC CloseSerialChannel ( int masterId , int slaveId , int chnlId )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a8874f9d02b42d42e0b2d0692d0ecb26f

Close an opened serial channel for the specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave whose serial channel will be closed. [in] chnlId ID of the channel which will be closed.

Remarks

This function can only be called from a Windows application, and cannot be called from an RTX application built using the RTX SDK.

When calling this function from the C++ library, the EcApi_Win.lib library must be linked.

## Overload 2

```cpp
ECAPIFUNC CloseSerialChannel ( int slaveId , int chnlId )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a505b1aee4f5bbd03a5b62d37f40a9b91

Close an opened serial channel for the specified slave.

Parameters [in] slaveId ID of the slave whose serial channel will be closed. [in] chnlId ID of the channel which will be closed.

Remarks

This function can only be called from a Windows application, and cannot be called from an RTX application built using the RTX SDK.

When calling this function from the C++ library, the EcApi_Win.lib library must be linked.
