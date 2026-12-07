# wmx3Api::ecApi::EcLogOutputPdo

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::ecApi
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::EcLogOutputPdo
- EcLogOutputPdo
- slaveId
- index
- subIndex
- length
- data

Source pages:
- classwmx3_api_1_1ec_api_1_1_ec_log_output_pdo.html
- classwmx3_api_1_1ec_api_1_1_ec_log_output_pdo.html

Qualified members:
- wmx3Api::ecApi::EcLogOutputPdo::slaveId :: int slaveId
- wmx3Api::ecApi::EcLogOutputPdo::index :: unsigned int index
- wmx3Api::ecApi::EcLogOutputPdo::subIndex :: unsigned int subIndex
- wmx3Api::ecApi::EcLogOutputPdo::length :: int length

## Overview

This class defines log output of one pdo.

## Data members

Data member: int slaveId
Description: The slave id of logged data.

Data member: unsigned int index
Description: The index of logged pdo data.

Data member: unsigned int subIndex
Description: The subindex of logged pdo data.

Data member: int length
Description: The length of logged pdo data.

Data member: unsigned char data [ constants::maxLogPdoDataSize ]
Description: The logged pdo data.
