# wmx3Api::ecApi::int

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::int
- int
- EcSdoDownloadCallBack
- EcApi.h
- wmx3Api::ecApi
- EcSdoUploadCallBack
- EcRegisterWriteCallBack
- EcRegisterReadCallBack
- EcRegisterBroadcastWriteCallBack
- EcRegisterBroadcastReadCallBack
- EcSdoInfoGetODListCallBack
- EcSdoInfoGetEDListCallBack
- EcFoEReadCallBack
- EcFoEWriteCallBack
- EcSIIWriteCallBack
- EcSIIReadCallBack
- EcAoEReadCallBack
- EcAoEWriteCallBack
- EcAoEWriteControlCallBack
- EcSoEReadCallBack
- EcSoEWriteCallBack
- EcVoEReadCallBack
- EcVoEWriteCallBack

## Signatures

```cpp
typedef int(* EcSdoDownloadCallBack) (int result, int masterid, int slaveid, int index, int subindex, EcSdoType::T sdoType, int len, unsigned char *data, unsigned int errorCode)
```

```cpp
typedef int(* EcSdoUploadCallBack) (int result, int masterid, int slaveid, int index, int subindex, EcSdoType::T sdoType, int len, unsigned char *data, unsigned int errorCode)
```

```cpp
typedef int(* EcRegisterWriteCallBack) (int result, int masterid, int slaveid, int off, int len, unsigned char *data)
```

```cpp
typedef int(* EcRegisterReadCallBack) (int result, int masterid, int slaveid, int off, int len, unsigned char *data)
```

```cpp
typedef int(* EcRegisterBroadcastWriteCallBack) (int result, int masterid, int off, int len, unsigned char *data, int wkc)
```

```cpp
typedef int(* EcRegisterBroadcastReadCallBack) (int result, int masterid, int off, int len, unsigned char *data, int wkc)
```

```cpp
typedef int(* EcSdoInfoGetODListCallBack) (int result, int masterid, int slaveid, EcObjectDescriptionListType::T type, EcSlaveSdoInfoObjectDescriptionList *list)
```

```cpp
typedef int(* EcSdoInfoGetEDListCallBack) (int result, int masterid, int slaveid, int index, EcSlaveSdoInfoEntryDescriptionList *list)
```

```cpp
typedef int(* EcFoEReadCallBack) (int result, int masterid, int slaveId, wchar_t *filePath, char *fileName, unsigned int password, unsigned int errorCode)
```

```cpp
typedef int(* EcFoEWriteCallBack) (int result, int masterid, int slaveId, wchar_t *filePath, char *fileName, unsigned int password, unsigned int errorCode)
```

```cpp
typedef int(* EcSIIWriteCallBack) (int result, int masterid, int slaveid, int addr, int len, unsigned char *data)
```

```cpp
typedef int(* EcSIIReadCallBack) (int result, int masterid, int slaveid, int addr, int len, unsigned char *data)
```

```cpp
typedef int(* EcAoEReadCallBack) (int result, int masterid, int slaveId, unsigned char targetNetId[6], unsigned short targetPort, unsigned char senderNetId[6], unsigned short senderPort, unsigned int indexGroup, unsigned int indexOffset,
unsigned int readLength, unsigned char *aoeBuff, unsigned int errorCode)
```

```cpp
typedef int(* EcAoEWriteCallBack) (int result, int masterid, int slaveId, unsigned char targetNetId[6], unsigned short targetPort, unsigned char senderNetId[6], unsigned short senderPort, unsigned int indexGroup, unsigned int indexOffset,
unsigned int writeLength, unsigned char *aoeData, unsigned int errorCode)
```

```cpp
typedef int(* EcAoEWriteControlCallBack) (int result, int masterid, int slaveId, unsigned char targetNetId[6], unsigned short targetPort, unsigned char senderNetId[6], unsigned short senderPort, unsigned short aoeState, unsigned short
deviceState, unsigned int writeLength, unsigned char *aoeData, unsigned int errorCode)
```

```cpp
typedef int(* EcSoEReadCallBack) (int result, int masterid, int slaveId, unsigned char driveNo, unsigned char elementFlags, unsigned short idn, unsigned int buffSize, unsigned char *readSoEBuffer, unsigned int errorCode)
```

```cpp
typedef int(* EcSoEWriteCallBack) (int result, int masterid, int slaveId, unsigned char driveNo, unsigned char elementFlags, unsigned short idn, unsigned int dataSize, unsigned char *writeSoEData, unsigned int errorCode)
```

```cpp
typedef int(* EcVoEReadCallBack) (int result, int masterid, int slaveId, unsigned int vendorId, unsigned short vendorType, unsigned int readDataSize, unsigned char *readVoEBuffer)
```

```cpp
typedef int(* EcVoEWriteCallBack) (int result, int masterid, int slaveId, unsigned int vendorId, unsigned short vendorType, unsigned int writeDataSize, unsigned char *writeAoEData)
```

## Overload 1

```cpp
typedef int(* EcAoEReadCallBack) (int result, int masterid, int slaveId, unsigned char targetNetId[6], unsigned short targetPort, unsigned char senderNetId[6], unsigned short senderPort, unsigned int indexGroup, unsigned int indexOffset,
unsigned int readLength, unsigned char *aoeBuff, unsigned int errorCode)
```

Source: namespacewmx3_api_1_1ec_api.html#aa925bd1694d968b685c663802f54412d

Callback function for the AoERead function.

Parameters [in] result Error code of the executed AoERead function. [in] masterid Master ID. [in] slaveId Slave ID. [in] targetNetId Target NetId. [in] targetPort Target port. [in] senderNetId Sender NetId. [in] senderPort Sender port. [in]
indexGroup Index group. [in] indexOffset Index offset. [in] readLength Length of read AoE data. [in] aoeBuff Read AoE data. [in] errorCode AoE error code.

## Overload 2

```cpp
typedef int(* EcAoEWriteCallBack) (int result, int masterid, int slaveId, unsigned char targetNetId[6], unsigned short targetPort, unsigned char senderNetId[6], unsigned short senderPort, unsigned int indexGroup, unsigned int indexOffset,
unsigned int writeLength, unsigned char *aoeData, unsigned int errorCode)
```

Source: namespacewmx3_api_1_1ec_api.html#a51595de45cab9ca3cbd05a04d8a4104d

Callback function for the AoEWrite function.

Parameters [in] result Error code of the executed AoEWrite function. [in] masterid Master ID. [in] slaveId Slave ID. [in] targetNetId Target NetId. [in] targetPort Target port. [in] senderNetId Sender NetId. [in] senderPort Sender port.
[in] indexGroup Index group. [in] indexOffset Index offset. [in] writeLength Length of written AoE data. [in] aoeData Written AoE data. [in] errorCode AoE error code.

## Overload 3

```cpp
typedef int(* EcAoEWriteControlCallBack) (int result, int masterid, int slaveId, unsigned char targetNetId[6], unsigned short targetPort, unsigned char senderNetId[6], unsigned short senderPort, unsigned short aoeState, unsigned short
deviceState, unsigned int writeLength, unsigned char *aoeData, unsigned int errorCode)
```

Source: namespacewmx3_api_1_1ec_api.html#a6286a3f2b18e41e642b41e3478c3a117

Callback function for the AoEWriteControl function.

Parameters [in] result Error code of the executed AoEWriteControl function. [in] masterid Master ID. [in] slaveId Slave ID. [in] targetNetId Target NetId. [in] targetPort Target port. [in] senderNetId Sender NetId. [in] senderPort Sender
port. [in] aoeState AoE state. [in] deviceState Device state. [in] writeLength Length of written AoE control data. [in] aoeData Written AoE control data. [in] errorCode AoE error code.

## Overload 4

```cpp
typedef int(* EcFoEReadCallBack) (int result, int masterid, int slaveId, wchar_t *filePath, char *fileName, unsigned int password, unsigned int errorCode)
```

Source: namespacewmx3_api_1_1ec_api.html#aa00f07a296d89f35072cfb132fa1b27c

Callback function for the FoERead function.

Parameters [in] result Error code of the executed FoERead function. [in] masterid Master ID. [in] slaveId Slave ID. [in] filePath FoE file path. [in] fileName FoE file name. [in] password FoE password. [in] errorCode FoE error code.

## Overload 5

```cpp
typedef int(* EcFoEWriteCallBack) (int result, int masterid, int slaveId, wchar_t *filePath, char *fileName, unsigned int password, unsigned int errorCode)
```

Source: namespacewmx3_api_1_1ec_api.html#a6581cdda41e7bfd961819a9b7c6ccefc

Callback function for the FoEWrite function.

Parameters [in] result Error code of the executed FoEWrite function. [in] masterid Master ID. [in] slaveId Slave ID. [in] filePath FoE file path. [in] fileName FoE file name. [in] password FoE password. [in] errorCode FoE error code.

## Overload 6

```cpp
typedef int(* EcRegisterBroadcastReadCallBack) (int result, int masterid, int off, int len, unsigned char *data, int wkc)
```

Source: namespacewmx3_api_1_1ec_api.html#abf84c6a6d6b9b84bae074b23662c8568

Callback function for the RegisterBroadcastRead function.

Parameters [in] result Error code of the executed RegisterBroadcastRead function. [in] masterid Master ID. [in] off Register offset. [in] len Register length. [in] data Register data. [in] wkc Broadcast working count.

## Overload 7

```cpp
typedef int(* EcRegisterBroadcastWriteCallBack) (int result, int masterid, int off, int len, unsigned char *data, int wkc)
```

Source: namespacewmx3_api_1_1ec_api.html#a7391b529a1982692ea377e78205c4d65

Callback function for the RegisterBroadcastWrite function.

Parameters [in] result Error code of the executed RegisterBroadcastWrite function. [in] masterid Master ID. [in] off Register offset. [in] len Register length. [in] data Register data. [in] wkc Broadcast working count.

## Overload 8

```cpp
typedef int(* EcRegisterReadCallBack) (int result, int masterid, int slaveid, int off, int len, unsigned char *data)
```

Source: namespacewmx3_api_1_1ec_api.html#ac251d62d4b3020e8ce45cb8857f62cff

Callback function for the RegisterRead function.

Parameters [in] result Error code of the executed RegisterRead function. [in] masterid Master ID. [in] slaveid Slave ID. [in] off Register offset. [in] len Register length. [in] data Register data.

## Overload 9

```cpp
typedef int(* EcRegisterWriteCallBack) (int result, int masterid, int slaveid, int off, int len, unsigned char *data)
```

Source: namespacewmx3_api_1_1ec_api.html#a870c9568e93034a8213176867dc4c504

Callback function for the RegisterWrite function.

Parameters [in] result Error code of the executed RegisterWrite function. [in] masterid Master ID. [in] slaveid Slave ID. [in] off Register offset. [in] len Register length. [in] data Register data.

## Overload 10

```cpp
typedef int(* EcSIIReadCallBack) (int result, int masterid, int slaveid, int addr, int len, unsigned char *data)
```

Source: namespacewmx3_api_1_1ec_api.html#a7897f6a2030e13ae696d170a31d9e74d

Callback function for the SIIRead function.

Parameters [in] result Error code of the executed SIIRead function. [in] masterid Master ID. [in] slaveId Slave ID. [in] addr SII EEPROM read address. [in] len SII EEPROM read length. [in] data SII EEPROM read data.

## Overload 11

```cpp
typedef int(* EcSIIWriteCallBack) (int result, int masterid, int slaveid, int addr, int len, unsigned char *data)
```

Source: namespacewmx3_api_1_1ec_api.html#a1e36b98120b32ece7d47593c2a335037

Callback function for the SIIWrite function.

Parameters [in] result Error code of the executed SIIWrite function. [in] masterid Master ID. [in] slaveId Slave ID. [in] addr SII EEPROM written address. [in] len SII EEPROM written length. [in] data SII EEPROM written data.

## Overload 12

```cpp
typedef int(* EcSdoDownloadCallBack) (int result, int masterid, int slaveid, int index, int subindex, EcSdoType::T sdoType, int len, unsigned char *data, unsigned int errorCode)
```

Source: namespacewmx3_api_1_1ec_api.html#af134992a4fc82e888d1ac0c9c452e538

Callback function for the SdoDownload function.

Parameters [in] result Error code of the executed SdoDownload function. [in] masterid Master ID. [in] slaveid Slave ID. [in] index SDO index. [in] subindex SDO subindex. [in] sdoType SDO Type . [in] len SDO length. [in] data Downloaded SDO
data. [in] errorCode SDO error code.

## Overload 13

```cpp
typedef int(* EcSdoInfoGetEDListCallBack) (int result, int masterid, int slaveid, int index, EcSlaveSdoInfoEntryDescriptionList *list)
```

Source: namespacewmx3_api_1_1ec_api.html#a15a2382712e289247524aa8b3a4ad4d9

Callback function for the GetSdoInfoEDList function.

Parameters [in] result Error code of the executed GetSdoInfoEDList function. [in] masterid Master ID. [in] slaveid Slave ID. [in] index OD index from which ED list was got. [in] list Obtained ED list .

## Overload 14

```cpp
typedef int(* EcSdoInfoGetODListCallBack) (int result, int masterid, int slaveid, EcObjectDescriptionListType::T type, EcSlaveSdoInfoObjectDescriptionList *list)
```

Source: namespacewmx3_api_1_1ec_api.html#ad20d73389d4251646110b488ebd2431b

Callback function for the GetSdoInfoODList function.

Parameters [in] result Error code of the executed GetSdoInfoODList function. [in] masterid Master ID. [in] slaveid Slave ID. [in] type OD list type . [in] list Obtained OD list .

## Overload 15

```cpp
typedef int(* EcSdoUploadCallBack) (int result, int masterid, int slaveid, int index, int subindex, EcSdoType::T sdoType, int len, unsigned char *data, unsigned int errorCode)
```

Source: namespacewmx3_api_1_1ec_api.html#a6a34e4b55dc2cc16e97ff634d7606f97

Callback function for the SdoUpload function.

Parameters [in] result Error code of the executed SdoUpload function. [in] masterid Master ID. [in] slaveid Slave ID. [in] index SDO index. [in] subindex SDO subindex. [in] sdoType SDO Type . [in] len SDO length. [in] data Uploaded SDO
data. [in] errorCode SDO error code.

## Overload 16

```cpp
typedef int(* EcSoEReadCallBack) (int result, int masterid, int slaveId, unsigned char driveNo, unsigned char elementFlags, unsigned short idn, unsigned int buffSize, unsigned char *readSoEBuffer, unsigned int errorCode)
```

Source: namespacewmx3_api_1_1ec_api.html#a9ae5400d7fcaf82368f6df5d4b67d87c

Callback function for the SoERead function.

Parameters [in] result Error code of the executed SoERead function. [in] masterid Master ID. [in] slaveId Slave ID. [in] driveNo Drive No. [in] elementFlags Element flags. [in] idn IDN. [in] buffSize Length of read SoE data. [in]
readSoEBuffer Read SoE data. [in] errorCode SoE error code.

## Overload 17

```cpp
typedef int(* EcSoEWriteCallBack) (int result, int masterid, int slaveId, unsigned char driveNo, unsigned char elementFlags, unsigned short idn, unsigned int dataSize, unsigned char *writeSoEData, unsigned int errorCode)
```

Source: namespacewmx3_api_1_1ec_api.html#ab0c5ce150259962c50b5772a0701ceda

Callback function for the SoEWrite function.

Parameters [in] result Error code of the executed SoEWrite function. [in] masterid Master ID. [in] slaveId Slave ID. [in] driveNo Drive No. [in] elementFlags Element flags. [in] idn IDN. [in] dataSize Length of written SoE data. [in]
writeSoEData Written SoE data. [in] errorCode SoE error code.

## Overload 18

```cpp
typedef int(* EcVoEReadCallBack) (int result, int masterid, int slaveId, unsigned int vendorId, unsigned short vendorType, unsigned int readDataSize, unsigned char *readVoEBuffer)
```

Source: namespacewmx3_api_1_1ec_api.html#a3eb7771cf17d9d939e8fd604b4e1d76d

Callback function for the VoERead function.

Parameters [in] result Error code of the executed VoERead function. [in] masterid Master ID. [in] slaveId Slave ID. [in] vendorId Vendor ID. [in] vendorType Vendor type. [in] readDataSize Length of read VoE data. [in] readVoEBuffer Read VoE
data.

## Overload 19

```cpp
typedef int(* EcVoEWriteCallBack) (int result, int masterid, int slaveId, unsigned int vendorId, unsigned short vendorType, unsigned int writeDataSize, unsigned char *writeAoEData)
```

Source: namespacewmx3_api_1_1ec_api.html#aa96f53709c52cd41997d3797a25c0203

Callback function for the VoEWrite function.

Parameters [in] result Error code of the executed VoEWrite function. [in] masterid Master ID. [in] slaveId Slave ID. [in] vendorId Vendor ID. [in] vendorType Vendor type. [in] writeDataSize Length of written VoE data. [in] writeAoEData
Written VoE data.
