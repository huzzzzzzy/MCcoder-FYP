# wmx3Api::ecApi::EcLogOutputData

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: type
Owner: wmx3Api::ecApi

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
