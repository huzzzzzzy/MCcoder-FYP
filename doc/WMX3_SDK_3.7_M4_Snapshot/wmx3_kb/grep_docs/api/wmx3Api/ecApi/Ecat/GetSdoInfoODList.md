# wmx3Api::ecApi::Ecat::GetSdoInfoODList

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::GetSdoInfoODList
- GetSdoInfoODList
- wmx3Api::ecApi::Ecat
- ECAPIFUNC GetSdoInfoODList(int slaveId, EcObjectDescriptionListType::T type, EcSlaveSdoInfoObjectDescriptionList* list)
- ECAPIFUNC GetSdoInfoODList(int masterId, int slaveId, EcObjectDescriptionListType::T type, EcSlaveSdoInfoObjectDescriptionList* list)
- ECAPIFUNC GetSdoInfoODList(int slaveId, EcObjectDescriptionListType::T type, EcSdoInfoGetODListCallBack callbackFunc, unsigned int waitTime)
- ECAPIFUNC GetSdoInfoODList(int masterId, int slaveId, EcObjectDescriptionListType::T type, EcSdoInfoGetODListCallBack callbackFunc, unsigned int waitTime)

## Signatures

```cpp
ECAPIFUNC GetSdoInfoODList ( int slaveId , EcObjectDescriptionListType::T type , EcSlaveSdoInfoObjectDescriptionList * list )
```

```cpp
ECAPIFUNC GetSdoInfoODList ( int masterId , int slaveId , EcObjectDescriptionListType::T type , EcSlaveSdoInfoObjectDescriptionList * list )
```

```cpp
ECAPIFUNC GetSdoInfoODList ( int slaveId , EcObjectDescriptionListType::T type , EcSdoInfoGetODListCallBack callbackFunc , unsigned int waitTime )
```

```cpp
ECAPIFUNC GetSdoInfoODList ( int masterId , int slaveId , EcObjectDescriptionListType::T type , EcSdoInfoGetODListCallBack callbackFunc , unsigned int waitTime )
```

## Overload 1

```cpp
ECAPIFUNC GetSdoInfoODList ( int masterId , int slaveId , EcObjectDescriptionListType::T type , EcSdoInfoGetODListCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a1d7248165a415de7ae49f743103dc173

Get the OD list from the specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave from which the OD list will be obtained. [in] type OD list type. [in] callbackFunc A pointer to a callback function which will be called
when the process of getting the OD list is done. [in] waitTime An error will be returned if the OD list getting process is not finished within the specified wait time.

## Overload 2

```cpp
ECAPIFUNC GetSdoInfoODList ( int masterId , int slaveId , EcObjectDescriptionListType::T type , EcSlaveSdoInfoObjectDescriptionList * list )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a9e779e9f273bdd3a13afe3815a06084e

Get the OD list from the specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave from which the OD list will be obtained. [in] type OD list type. [out] list A pointer to EcSlaveSdoInfoObjectDescriptionList to which the
obtained OD List will be filled in.

## Overload 3

```cpp
ECAPIFUNC GetSdoInfoODList ( int slaveId , EcObjectDescriptionListType::T type , EcSdoInfoGetODListCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#afe28dd2e51c4c58758b9b70fdc636810

Get the OD list from the specified slave.

Parameters [in] slaveId ID of the slave from which the OD list will be obtained. [in] type OD list type. [in] callbackFunc A pointer to a callback function which will be called when the process of getting the OD list is done. [in] waitTime
An error will be returned if the OD list getting process is not finished within the specified wait time.

## Overload 4

```cpp
ECAPIFUNC GetSdoInfoODList ( int slaveId , EcObjectDescriptionListType::T type , EcSlaveSdoInfoObjectDescriptionList * list )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a69a56557ac7c66f1a62ae1ae190a2b1d

Get the OD list from the specified slave.

Parameters [in] slaveId ID of the slave from which the OD list will be obtained. [in] type OD list type. [out] list A pointer to EcSlaveSdoInfoObjectDescriptionList to which the obtained OD List will be filled in.
