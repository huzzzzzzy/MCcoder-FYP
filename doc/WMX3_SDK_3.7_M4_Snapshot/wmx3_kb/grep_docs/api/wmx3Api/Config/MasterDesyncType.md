# wmx3Api::Config::MasterDesyncType

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::MasterDesyncType
- MasterDesyncType
- Config_MasterDesyncType
- Config::MasterDesyncType
- NoAction
- ServoOff
- DecServoOff
- Dec

Source pages:
- classwmx3_api_1_1_config_1_1_master_desync_type.html
- classwmx3_api_1_1_config_1_1_master_desync_type.html

Enum values:
- wmx3Api::Config::MasterDesyncType::NoAction
- wmx3Api::Config::MasterDesyncType::ServoOff
- wmx3Api::Config::MasterDesyncType::DecServoOff
- wmx3Api::Config::MasterDesyncType::Dec

## Overview

This enumerator class enumerates the actions to take for the master axis when one of the slave axes becomes de-synchronized.

## Enumerator documentation

Enumerator: wmx3Api::Config::MasterDesyncType::NoAction
Description: No additional action is taken.

Enumerator: wmx3Api::Config::MasterDesyncType::ServoOff
Description: A servo off signal is sent to the master axis.

Enumerator: wmx3Api::Config::MasterDesyncType::DecServoOff
Description: The master axis will decelerate to a stop at the deceleration specified in the Master Desync Dec parameter, and then a servo off signal will be sent to the master axis.

Enumerator: wmx3Api::Config::MasterDesyncType::Dec
Description: The master axis will decelerate to a stop at the deceleration specified in the Master Desync Dec parameter.
