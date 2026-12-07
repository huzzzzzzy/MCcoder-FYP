# wmx3Api::ecApi::constants

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::ecApi
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::constants
- constants
- maxMasters
- EcApi.h
- maxSlaves
- maxSlaveAxes
- maxEniFilePathLen
- maxFoEFilePathLen
- maxFoEFileNameLen
- maxSdoInfoNameLen
- maxSdoInfoODListSize
- maxSdoInfoEDListSize
- maxLogPdoSize
- maxLogPdoDataSize
- maxMappedRxPdo
- maxMappedTxPdo

Source pages:
- namespacewmx3_api_1_1ec_api_1_1constants.html
- namespacewmx3_api_1_1ec_api_1_1constants.html

## Overview

This namespace contains defined constants used by the library.

## Data members

Data member: static const int maxMasters = 2
Description: The maximum number of masters that are held by EcMasterInfoList.

Data member: static const int maxSlaves = 256
Description: The maximum number of slaves that are held by MasterInfo.

Data member: static const int maxSlaveAxes = 16
Description: The maximum number of axes that are held by SlaveInfo.

Data member: static const int maxEniFilePathLen = 256
Description: The maximum number of characters that are used to specify the ENI file path.

Data member: static const int maxFoEFilePathLen = 256
Description: The maximum number of characters that are used to specify the FoE file path.

Data member: static const int maxFoEFileNameLen = 64
Description: The maximum number of characters that are used to specify the FoE name.

Data member: static const int maxSdoInfoNameLen = 64
Description: The maximum number of characters that are used to specify the OD (Object Description) name in SDO info.

Data member: static const int maxSdoInfoODListSize = 450
Description: The maximum size of the OD (Object Description) list.

Data member: static const int maxSdoInfoEDListSize = 256
Description: The maximum size of the ED (Entry Description) list.

Data member: static const int maxLogPdoSize = 256
Description: The maximum size of the pdo size which could be logged.

Data member: static const int maxLogPdoDataSize = 8
Description: The maximum size of the pdo data size which could be logged.

Data member: static const int maxMappedRxPdo = 128
Description: TODO:

Data member: static const int maxMappedTxPdo = 128
Description: TODO:
