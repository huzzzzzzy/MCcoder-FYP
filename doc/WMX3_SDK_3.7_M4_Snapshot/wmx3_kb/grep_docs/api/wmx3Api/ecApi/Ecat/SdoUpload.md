# wmx3Api::ecApi::Ecat::SdoUpload

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::SdoUpload
- SdoUpload
- wmx3Api::ecApi::Ecat
- ECAPIFUNC SdoUpload(int slaveId, int index, int subindex, int sdoBuffSize, unsigned char* sdoBuff, unsigned int* actualSize, unsigned int* errCode, unsigned int waitTime = 0)
- ECAPIFUNC SdoUpload(int masterId, int slaveId, int index, int subindex, int sdoBuffSize, unsigned char* sdoBuff, unsigned int* actualSize, unsigned int* errCode, unsigned int waitTime = 0)
- ECAPIFUNC SdoUpload(int slaveId, int index, int subindex, EcSdoUploadCallBack callbackFunc, unsigned int waitTime)
- ECAPIFUNC SdoUpload(int masterId, int slaveId, int index, int subindex, EcSdoUploadCallBack callbackFunc, unsigned int waitTime)
- ECAPIFUNC SdoUpload(int slaveId, int index, int subindex, EcSdoType::T sdoType, int sdoBuffSize, unsigned char* sdoBuff, unsigned int* actualSize, unsigned int* errCode, unsigned int waitTime = 0, BOOL complete = FALSE)
- ECAPIFUNC SdoUpload(int masterId, int slaveId, int index, int subindex, EcSdoType::T sdoType, int sdoBuffSize, unsigned char* sdoBuff, unsigned int* actualSize, unsigned int* errCode, unsigned int waitTime = 0, BOOL complete = FALSE)
- ECAPIFUNC SdoUpload(int slaveId, int index, int subindex, EcSdoType::T sdoType, EcSdoUploadCallBack callbackFunc, unsigned int waitTime, BOOL complete = FALSE)
- ECAPIFUNC SdoUpload(int masterId, int slaveId, int index, int subindex, EcSdoType::T sdoType, EcSdoUploadCallBack callbackFunc, unsigned int waitTime, BOOL complete = FALSE)

## Signatures

```cpp
ECAPIFUNC SdoUpload ( int slaveId , int index , int subindex , int sdoBuffSize , unsigned char * sdoBuff , unsigned int * actualSize , unsigned int * errCode , unsigned int waitTime = 0 )
```

```cpp
ECAPIFUNC SdoUpload ( int masterId , int slaveId , int index , int subindex , int sdoBuffSize , unsigned char * sdoBuff , unsigned int * actualSize , unsigned int * errCode , unsigned int waitTime = 0 )
```

```cpp
ECAPIFUNC SdoUpload ( int slaveId , int index , int subindex , EcSdoUploadCallBack callbackFunc , unsigned int waitTime )
```

```cpp
ECAPIFUNC SdoUpload ( int masterId , int slaveId , int index , int subindex , EcSdoUploadCallBack callbackFunc , unsigned int waitTime )
```

```cpp
ECAPIFUNC SdoUpload ( int slaveId , int index , int subindex , EcSdoType::T sdoType , int sdoBuffSize , unsigned char * sdoBuff , unsigned int * actualSize , unsigned int * errCode , unsigned int waitTime = 0 , BOOL complete = FALSE )
```

```cpp
ECAPIFUNC SdoUpload ( int masterId , int slaveId , int index , int subindex , EcSdoType::T sdoType , int sdoBuffSize , unsigned char * sdoBuff , unsigned int * actualSize , unsigned int * errCode , unsigned int waitTime = 0 , BOOL complete
= FALSE )
```

```cpp
ECAPIFUNC SdoUpload ( int slaveId , int index , int subindex , EcSdoType::T sdoType , EcSdoUploadCallBack callbackFunc , unsigned int waitTime , BOOL complete = FALSE )
```

```cpp
ECAPIFUNC SdoUpload ( int masterId , int slaveId , int index , int subindex , EcSdoType::T sdoType , EcSdoUploadCallBack callbackFunc , unsigned int waitTime , BOOL complete = FALSE )
```

## Overload 1

```cpp
ECAPIFUNC SdoUpload ( int masterId , int slaveId , int index , int subindex , EcSdoType::T sdoType , EcSdoUploadCallBack callbackFunc , unsigned int waitTime , BOOL complete = FALSE )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a253eb480ca95b6f792baa81635f8690a

Upload data from the specified slave SDO.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave from which SDO data will be uploaded. [in] index SDO index. [in] subindex SDO subindex. [in] sdoType SDO upload type. [in] callbackFunc A
pointer to a callback function which will be called when the SDO upload process is done. [in] waitTime An error will be returned if the SDO upload process is not finished within the specified wait time. [in] complete Enable the complete
access.

## Overload 2

```cpp
ECAPIFUNC SdoUpload ( int masterId , int slaveId , int index , int subindex , EcSdoType::T sdoType , int sdoBuffSize , unsigned char * sdoBuff , unsigned int * actualSize , unsigned int * errCode , unsigned int waitTime = 0 , BOOL complete
= FALSE )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a1e054cf8c5beb0ab85019aa5355998fa

Upload data from the specified slave SDO.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave from which SDO data will be uploaded. [in] index SDO index. [in] subindex SDO subindex. [in] sdoType SDO upload type. [in] sdoBuffSize Size
of sdoBuff which is used to obtain the uploaded SDO data. [out] sdoBuff A pointer to an array to which the uploaded SDO data will be filled in. [out] actualSize A pointer to an unsigned int type to which the actual uploaded SDO data size
will be filled in. [out] errCode A pointer to an int type to which an SDO abort code from the slave will be filled in if there is any. [in] waitTime An error will be returned if the SDO upload process is not finished within the specified
wait time. [in] complete Enable the complete access.

## Overload 3

```cpp
ECAPIFUNC SdoUpload ( int masterId , int slaveId , int index , int subindex , EcSdoUploadCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a130f08df56bc6abd73ca620b1aa6c486

Upload data from the specified slave SDO.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave from which SDO data will be uploaded. [in] index SDO index. [in] subindex SDO subindex. [in] callbackFunc A pointer to a callback function
which will be called when the SDO upload process is done. [in] waitTime An error will be returned if the SDO upload process is not finished within the specified wait time.

Remarks

This function will upload SDO by expedited type in which SDO size just can be 1, 2 and 4 byte.

## Overload 4

```cpp
ECAPIFUNC SdoUpload ( int masterId , int slaveId , int index , int subindex , int sdoBuffSize , unsigned char * sdoBuff , unsigned int * actualSize , unsigned int * errCode , unsigned int waitTime = 0 )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a7f9537870d5e983e2023c5ff40bc6d5e

Upload data from the specified slave SDO.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave from which SDO data will be uploaded. [in] index SDO index. [in] subindex SDO subindex. [in] sdoBuffSize Size of sdoBuff which is used to
obtain the uploaded SDO data. [out] sdoBuff A pointer to an array to which the uploaded SDO data will be filled in. [out] actualSize A pointer to an unsigned int type to which the actual uploaded SDO data size will be filled in. [out]
errCode A pointer to an int type to which an SDO abort code from the slave will be filled in if there is any. [in] waitTime An error will be returned if the SDO upload process is not finished within the specified wait time.

Remarks

This function will upload SDO by expedited type in which SDO size just can be 1, 2 and 4 byte.

## Overload 5

```cpp
ECAPIFUNC SdoUpload ( int slaveId , int index , int subindex , EcSdoType::T sdoType , EcSdoUploadCallBack callbackFunc , unsigned int waitTime , BOOL complete = FALSE )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a4e0480d16d02a5b881bb0528f0ced2cd

Upload data from the specified slave SDO.

Parameters [in] slaveId ID of the slave from which SDO data will be uploaded. [in] index SDO index. [in] subindex SDO subindex. [in] sdoType SDO upload type. [in] callbackFunc A pointer to a callback function which will be called when the
SDO upload process is done. [in] waitTime An error will be returned if the SDO upload process is not finished within the specified wait time. [in] complete Enable the complete access.

## Overload 6

```cpp
ECAPIFUNC SdoUpload ( int slaveId , int index , int subindex , EcSdoType::T sdoType , int sdoBuffSize , unsigned char * sdoBuff , unsigned int * actualSize , unsigned int * errCode , unsigned int waitTime = 0 , BOOL complete = FALSE )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#ac39a37a7fbe594f1cea5437b7c7d6b20

Upload data from the specified slave SDO.

Parameters [in] slaveId ID of the slave from which SDO data will be uploaded. [in] index SDO index. [in] subindex SDO subindex. [in] sdoType SDO upload type. [in] sdoBuffSize Size of sdoBuff which is used to obtain the uploaded SDO data.
[out] sdoBuff A pointer to an array to which the uploaded SDO data will be filled in. [out] actualSize A pointer to an unsigned int type to which the actual uploaded SDO data size will be filled in. [out] errCode A pointer to an int type to
which an SDO abort code from the slave will be filled in if there is any. [in] waitTime An error will be returned if the SDO upload process is not finished within the specified wait time. [in] complete Enable the complete access.

## Overload 7

```cpp
ECAPIFUNC SdoUpload ( int slaveId , int index , int subindex , EcSdoUploadCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#ac47813664385823c79b9c0575a8893ef

Upload data from the specified slave SDO.

Parameters [in] slaveId ID of the slave from which SDO data will be uploaded. [in] index SDO index. [in] subindex SDO subindex. [in] callbackFunc A pointer to a callback function which will be called when the SDO upload process is done.
[in] waitTime An error will be returned if the SDO upload process is not finished within the specified wait time.

Remarks

This function will upload SDO by expedited type in which SDO size just can be 1, 2 and 4 byte.

## Overload 8

```cpp
ECAPIFUNC SdoUpload ( int slaveId , int index , int subindex , int sdoBuffSize , unsigned char * sdoBuff , unsigned int * actualSize , unsigned int * errCode , unsigned int waitTime = 0 )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a6c0393c3fa59432294b44e7fd014af12

Upload data from the specified slave SDO.

Parameters [in] slaveId ID of the slave from which SDO data will be uploaded. [in] index SDO index. [in] subindex SDO subindex. [in] sdoBuffSize Size of sdoBuff which is used to obtain the uploaded SDO data. [out] sdoBuff A pointer to an
array to which the uploaded SDO data will be filled in. [out] actualSize A pointer to an unsigned int type to which the actual uploaded SDO data size will be filled in. [out] errCode A pointer to an int type to which an SDO abort code from
the slave will be filled in if there is any. [in] waitTime An error will be returned if the SDO upload process is not finished within the specified wait time.

Remarks

This function will upload SDO by expedited type in which SDO size just can be 1, 2 and 4 byte.
