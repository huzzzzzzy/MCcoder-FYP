# wmx3Api::ecApi::Ecat::GetSdoInfoEDList

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::GetSdoInfoEDList
- GetSdoInfoEDList
- wmx3Api::ecApi::Ecat
- ECAPIFUNC GetSdoInfoEDList(int slaveId, int index, EcSlaveSdoInfoEntryDescriptionList* list)
- ECAPIFUNC GetSdoInfoEDList(int masterId, int slaveId, int index, EcSlaveSdoInfoEntryDescriptionList* list)
- ECAPIFUNC GetSdoInfoEDList(int slaveId, int index, EcSdoInfoGetEDListCallBack callbackFunc, unsigned int waitTime)
- ECAPIFUNC GetSdoInfoEDList(int masterId, int slaveId, int index, EcSdoInfoGetEDListCallBack callbackFunc, unsigned int waitTime)

## Signatures

```cpp
ECAPIFUNC GetSdoInfoEDList ( int slaveId , int index , EcSlaveSdoInfoEntryDescriptionList * list )
```

```cpp
ECAPIFUNC GetSdoInfoEDList ( int masterId , int slaveId , int index , EcSlaveSdoInfoEntryDescriptionList * list )
```

```cpp
ECAPIFUNC GetSdoInfoEDList ( int slaveId , int index , EcSdoInfoGetEDListCallBack callbackFunc , unsigned int waitTime )
```

```cpp
ECAPIFUNC GetSdoInfoEDList ( int masterId , int slaveId , int index , EcSdoInfoGetEDListCallBack callbackFunc , unsigned int waitTime )
```

## Overload 1

```cpp
ECAPIFUNC GetSdoInfoEDList ( int masterId , int slaveId , int index , EcSdoInfoGetEDListCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a7ba1a65d6205c11654ca195dedc9a4cf

Get the ED list from the specified slave's OD index.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave from which the ED list will be obtained. [in] index OD index from which the ED list will be obtained. [in] callbackFunc A pointer to a
callback function which will be called when the process of getting the ED list is done. [in] waitTime An error will be returned if the ED list getting process is not finished within the specified wait time.

## Overload 2

```cpp
ECAPIFUNC GetSdoInfoEDList ( int masterId , int slaveId , int index , EcSlaveSdoInfoEntryDescriptionList * list )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a15b7602ee6531eb1717a743560ef2ae3

Get the ED list from the specified slave's OD index.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave from which the ED list will be obtained. [in] index OD index from which the ED list will be obtained. [out] list A pointer to
EcSlaveSdoInfoEntryDescriptionList to which the obtained ED List will be filled in.

## Overload 3

```cpp
ECAPIFUNC GetSdoInfoEDList ( int slaveId , int index , EcSdoInfoGetEDListCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a82085d0a624ae278d9f444daff7f6799

Get the ED list from the specified slave's OD index.

Parameters [in] slaveId ID of the slave from which the ED list will be obtained. [in] index OD index from which the ED list will be obtained. [in] callbackFunc A pointer to a callback function which will be called when the process of
getting the ED list is done. [in] waitTime An error will be returned if the ED list getting process is not finished within the specified wait time.

## Overload 4

```cpp
ECAPIFUNC GetSdoInfoEDList ( int slaveId , int index , EcSlaveSdoInfoEntryDescriptionList * list )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#abf7f58c8b7755aff5f6f561716f0e47a

Get the ED list from the specified slave's OD index.

Parameters [in] slaveId ID of the slave from which the ED list will be obtained. [in] index OD index from which the ED list will be obtained. [out] list A pointer to EcSlaveSdoInfoEntryDescriptionList to which the obtained ED List will be
filled in.
