# wmx3Api::ecApi::Ecat::SdoDownload

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::SdoDownload
- SdoDownload
- wmx3Api::ecApi::Ecat
- ECAPIFUNC SdoDownload(int slaveId, int index, int subindex, int sdoDataSize, unsigned char* sdoData, unsigned int* errCode, unsigned int waitTime = 0)
- ECAPIFUNC SdoDownload(int masterId, int slaveId, int index, int subindex, int sdoDataSize, unsigned char* sdoData, unsigned int* errCode, unsigned int waitTime = 0)
- ECAPIFUNC SdoDownload(int slaveId, int index, int subindex, int sdoDataSize, unsigned char* sdoData, EcSdoDownloadCallBack callbackFunc, unsigned int waitTime)
- ECAPIFUNC SdoDownload(int masterId, int slaveId, int index, int subindex, int sdoDataSize, unsigned char* sdoData, EcSdoDownloadCallBack callbackFunc, unsigned int waitTime)
- ECAPIFUNC SdoDownload(int slaveId, int index, int subindex, EcSdoType::T sdoType, int sdoDataSize, unsigned char* sdoData, unsigned int* errCode, unsigned int waitTime = 0, BOOL complete = FALSE)
- ECAPIFUNC SdoDownload(int masterId, int slaveId, int index, int subindex, EcSdoType::T sdoType, int sdoDataSize, unsigned char* sdoData, unsigned int* errCode, unsigned int waitTime = 0, BOOL complete = FALSE)
- ECAPIFUNC SdoDownload(int slaveId, int index, int subindex, EcSdoType::T sdoType, int sdoDataSize, unsigned char* sdoData, EcSdoDownloadCallBack callbackFunc, unsigned int waitTime, BOOL complete = FALSE)
- ECAPIFUNC SdoDownload(int masterId, int slaveId, int index, int subindex, EcSdoType::T sdoType, int sdoDataSize, unsigned char* sdoData, EcSdoDownloadCallBack callbackFunc, unsigned int waitTime, BOOL complete = FALSE)

## Signatures

```cpp
ECAPIFUNC SdoDownload ( int slaveId , int index , int subindex , int sdoDataSize , unsigned char * sdoData , unsigned int * errCode , unsigned int waitTime = 0 )
```

```cpp
ECAPIFUNC SdoDownload ( int masterId , int slaveId , int index , int subindex , int sdoDataSize , unsigned char * sdoData , unsigned int * errCode , unsigned int waitTime = 0 )
```

```cpp
ECAPIFUNC SdoDownload ( int slaveId , int index , int subindex , int sdoDataSize , unsigned char * sdoData , EcSdoDownloadCallBack callbackFunc , unsigned int waitTime )
```

```cpp
ECAPIFUNC SdoDownload ( int masterId , int slaveId , int index , int subindex , int sdoDataSize , unsigned char * sdoData , EcSdoDownloadCallBack callbackFunc , unsigned int waitTime )
```

```cpp
ECAPIFUNC SdoDownload ( int slaveId , int index , int subindex , EcSdoType::T sdoType , int sdoDataSize , unsigned char * sdoData , unsigned int * errCode , unsigned int waitTime = 0 , BOOL complete = FALSE )
```

```cpp
ECAPIFUNC SdoDownload ( int masterId , int slaveId , int index , int subindex , EcSdoType::T sdoType , int sdoDataSize , unsigned char * sdoData , unsigned int * errCode , unsigned int waitTime = 0 , BOOL complete = FALSE )
```

```cpp
ECAPIFUNC SdoDownload ( int slaveId , int index , int subindex , EcSdoType::T sdoType , int sdoDataSize , unsigned char * sdoData , EcSdoDownloadCallBack callbackFunc , unsigned int waitTime , BOOL complete = FALSE )
```

```cpp
ECAPIFUNC SdoDownload ( int masterId , int slaveId , int index , int subindex , EcSdoType::T sdoType , int sdoDataSize , unsigned char * sdoData , EcSdoDownloadCallBack callbackFunc , unsigned int waitTime , BOOL complete = FALSE )
```

## Overload 1

```cpp
ECAPIFUNC SdoDownload ( int masterId , int slaveId , int index , int subindex , EcSdoType::T sdoType , int sdoDataSize , unsigned char * sdoData , EcSdoDownloadCallBack callbackFunc , unsigned int waitTime , BOOL complete = FALSE )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#ad24c4aa0c789463592eec49343df7b14

Download data to the specified slave SDO.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave to which SDO data will be downloaded. [in] index SDO index. [in] subindex SDO subindex. [in] sdoType SDO download type. [in] sdoDataSize
SDO data size. [in] sdoData SDO data. [in] callbackFunc A pointer to a callback function which will be called when the SDO download process is done. [in] waitTime An error will be returned if the SDO download process is not finished within
the specified wait time. [in] complete Enable the complete access.

## Overload 2

```cpp
ECAPIFUNC SdoDownload ( int masterId , int slaveId , int index , int subindex , EcSdoType::T sdoType , int sdoDataSize , unsigned char * sdoData , unsigned int * errCode , unsigned int waitTime = 0 , BOOL complete = FALSE )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a0f8e9cf475827a9876f889b49091704d

Download data to the specified slave SDO.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave to which SDO data will be downloaded. [in] index SDO index. [in] subindex SDO subindex. [in] sdoType SDO download type. [in] sdoDataSize
SDO data size. [in] sdoData SDO data. [out] errCode A pointer to an int type to which an SDO abort code from the slave will be filled in if there is any. [in] waitTime An error will be returned if the SDO download process is not finished
within the specified wait time. [in] complete Enable the complete access.

## Overload 3

```cpp
ECAPIFUNC SdoDownload ( int masterId , int slaveId , int index , int subindex , int sdoDataSize , unsigned char * sdoData , EcSdoDownloadCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a3d6af19459f065611d9e525f4741e1af

Download data to the specified slave SDO.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave to which SDO data will be downloaded. [in] index SDO index. [in] subindex SDO subindex. [in] sdoDataSize SDO data size. [in] sdoData SDO
data. [in] callbackFunc A pointer to a callback function which will be called when the SDO download process is done. [in] waitTime An error will be returned if the SDO download process is not finished within the specified wait time.

Remarks

This function will download SDO by expedited type in which SDO size just can be 1, 2 and 4 byte.

## Overload 4

```cpp
ECAPIFUNC SdoDownload ( int masterId , int slaveId , int index , int subindex , int sdoDataSize , unsigned char * sdoData , unsigned int * errCode , unsigned int waitTime = 0 )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a51f3e96d6cc2951de03096b95c5ae84a

Download data to the specified slave SDO.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave to which SDO data will be downloaded. [in] index SDO index. [in] subindex SDO subindex. [in] sdoDataSize SDO data size. [in] sdoData SDO
data. [out] errCode A pointer to an int type to which an SDO abort code from the slave will be filled in if there is any. [in] waitTime An error will be returned if the SDO download process is not finished within the specified wait time.

Remarks

This function will download SDO by expedited type in which SDO size just can be 1, 2 and 4 byte.

## Overload 5

```cpp
ECAPIFUNC SdoDownload ( int slaveId , int index , int subindex , EcSdoType::T sdoType , int sdoDataSize , unsigned char * sdoData , EcSdoDownloadCallBack callbackFunc , unsigned int waitTime , BOOL complete = FALSE )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#aed56d8c237bef6d2c46cb0ad9d33c4dd

Download data to the specified slave SDO.

Parameters [in] slaveId ID of the slave to which SDO data will be downloaded. [in] index SDO index. [in] subindex SDO subindex. [in] sdoType SDO download type. [in] sdoDataSize SDO data size. [in] sdoData SDO data. [in] callbackFunc A
pointer to a callback function which will be called when the SDO download process is done. [in] waitTime An error will be returned if the SDO download process is not finished within the specified wait time. [in] complete Enable the complete
access.

## Overload 6

```cpp
ECAPIFUNC SdoDownload ( int slaveId , int index , int subindex , EcSdoType::T sdoType , int sdoDataSize , unsigned char * sdoData , unsigned int * errCode , unsigned int waitTime = 0 , BOOL complete = FALSE )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a4fed3d9a14ed46bc7e3ca4f584162609

Download data to the specified slave SDO.

Parameters [in] slaveId ID of the slave to which SDO data will be downloaded. [in] index SDO index. [in] subindex SDO subindex. [in] sdoType SDO download type. [in] sdoDataSize SDO data size. [in] sdoData SDO data. [out] errCode A pointer
to an int type to which an SDO abort code from the slave will be filled in if there is any. [in] waitTime An error will be returned if the SDO download process is not finished within the specified wait time. [in] complete Enable the
complete access.

## Overload 7

```cpp
ECAPIFUNC SdoDownload ( int slaveId , int index , int subindex , int sdoDataSize , unsigned char * sdoData , EcSdoDownloadCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a935c1babe63425f3d2e8f087bcbededa

Download data to the specified slave SDO.

Parameters [in] slaveId ID of the slave to which SDO data will be downloaded. [in] index SDO index. [in] subindex SDO subindex. [in] sdoDataSize SDO data size. [in] sdoData SDO data. [in] callbackFunc A pointer to a callback function which
will be called when the SDO download process is done. [in] waitTime An error will be returned if the SDO download process is not finished within the specified wait time.

Remarks

This function will download SDO by expedited type in which SDO size just can be 1, 2 and 4 byte.

## Overload 8

```cpp
ECAPIFUNC SdoDownload ( int slaveId , int index , int subindex , int sdoDataSize , unsigned char * sdoData , unsigned int * errCode , unsigned int waitTime = 0 )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a79963c0ec3f0b0cde9ff5c240891fbd6

Download data to the specified slave SDO.

Parameters [in] slaveId ID of the slave to which SDO data will be downloaded. [in] index SDO index. [in] subindex SDO subindex. [in] sdoDataSize SDO data size. [in] sdoData SDO data. [out] errCode A pointer to an int type to which an SDO
abort code from the slave will be filled in if there is any. [in] waitTime An error will be returned if the SDO download process is not finished within the specified wait time.

Remarks

This function will download SDO by expedited type in which SDO size just can be 1, 2 and 4 byte.
