# wmx3Api::ecApi::EcLogOutputData

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::ecApi
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::EcLogOutputData
- EcLogOutputData
- masterId
- numOfPdo
- pdo

Source pages:
- classwmx3_api_1_1ec_api_1_1_ec_log_output_data.html
- classwmx3_api_1_1ec_api_1_1_ec_log_output_data.html

Qualified members:
- wmx3Api::ecApi::EcLogOutputData::masterId :: int masterId
- wmx3Api::ecApi::EcLogOutputData::numOfPdo :: int numOfPdo

## Overview

This class defines the output datas in one cycle.

## Data members

Data member: int masterId
Description: The master id of logged data.

Data member: int numOfPdo
Description: The size of pdo data array.

Data member: EcLogOutputPdo pdo [ constants::maxLogPdoSize ]
Description: The array of logged pdo datas.
