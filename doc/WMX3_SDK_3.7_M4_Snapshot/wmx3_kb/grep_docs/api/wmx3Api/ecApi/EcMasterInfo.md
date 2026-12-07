# wmx3Api::ecApi::EcMasterInfo

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::ecApi
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::EcMasterInfo
- EcMasterInfo
- id
- state
- mode
- numOfSlaves
- slaves
- statisticsInfo

Source pages:
- classwmx3_api_1_1ec_api_1_1_ec_master_info.html
- classwmx3_api_1_1ec_api_1_1_ec_master_info.html

Qualified members:
- wmx3Api::ecApi::EcMasterInfo::id :: int id
- wmx3Api::ecApi::EcMasterInfo::state :: EcStateMachine::T state
- wmx3Api::ecApi::EcMasterInfo::mode :: EcMasterMode::T mode
- wmx3Api::ecApi::EcMasterInfo::numOfSlaves :: unsigned int numOfSlaves
- wmx3Api::ecApi::EcMasterInfo::statisticsInfo :: EcMasterStatisticsInfo statisticsInfo

## Overview

This class describes the Master information.

## Data members

Data member: int id
Description: Master ID.

Data member: EcStateMachine::T state
Description: Current master state.

Data member: EcMasterMode::T mode
Description: Current master mode.

Data member: unsigned int numOfSlaves
Description: Number of slaves connecting to this master.

Data member: EcSlaveInfo slaves [ constants::maxSlaves ]
Description: Each slave information.

Data member: EcMasterStatisticsInfo statisticsInfo
Description: Statistics information.
