# wmx3Api::Config::EStopLevel1Type

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::EStopLevel1Type
- EStopLevel1Type
- Config_EStopLevel1Type
- Config::EStopLevel1Type
- Dec
- DecServoOff

Source pages:
- classwmx3_api_1_1_config_1_1_e_stop_level1_type.html
- classwmx3_api_1_1_config_1_1_e_stop_level1_type.html

Enum values:
- wmx3Api::Config::EStopLevel1Type::Dec
- wmx3Api::Config::EStopLevel1Type::DecServoOff

## Overview

This enumerator class enumerates the actions to take when a level 1 emergency stop is triggered.

## Enumerator documentation

Enumerator: wmx3Api::Config::EStopLevel1Type::Dec
Description: Any moving axes will decelerate to a stop at the E-Stop Dec set for that axis.

Enumerator: wmx3Api::Config::EStopLevel1Type::DecServoOff
Description: Any moving axes will decelerate to a stop at the E-Stop Dec set for that axis. A servo off signal will be sent to each axis as soon as it stops.
