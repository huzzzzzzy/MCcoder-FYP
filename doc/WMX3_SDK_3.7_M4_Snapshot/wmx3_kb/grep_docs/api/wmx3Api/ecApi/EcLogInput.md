# wmx3Api::ecApi::EcLogInput

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::ecApi
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::EcLogInput
- EcLogInput
- masterId
- numOfPdo
- pdo

Source pages:
- classwmx3_api_1_1ec_api_1_1_ec_log_input.html
- classwmx3_api_1_1ec_api_1_1_ec_log_input.html

Qualified members:
- wmx3Api::ecApi::EcLogInput::masterId :: int masterId
- wmx3Api::ecApi::EcLogInput::numOfPdo :: int numOfPdo

## Overview

This class specifies the pdo to be collected by the EcPlatform module.

Inheritance diagram for EcLogInput:

## Data members

Data member: int masterId
Description: Specifies the id of the master to collect log data.

Data member: int numOfPdo
Description: Specifies the number of pdo to collect log data.

Data member: EcLogInputPdo pdo [ constants::maxLogPdoSize ]
Description: Specifies the list of pdo whose data should be collected.
