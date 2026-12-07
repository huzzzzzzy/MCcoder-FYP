# wmx3Api::Config::SlaveDesyncType

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::SlaveDesyncType
- SlaveDesyncType
- Config_SlaveDesyncType
- Config::SlaveDesyncType
- NoAction
- ServoOff
- ResolveSync

Source pages:
- classwmx3_api_1_1_config_1_1_slave_desync_type.html
- classwmx3_api_1_1_config_1_1_slave_desync_type.html

Enum values:
- wmx3Api::Config::SlaveDesyncType::NoAction
- wmx3Api::Config::SlaveDesyncType::ServoOff
- wmx3Api::Config::SlaveDesyncType::ResolveSync

## Overview

This enumerator class enumerates the actions to take for the slave axis when the master axis becomes de-synchronized.

## Enumerator documentation

Enumerator: wmx3Api::Config::SlaveDesyncType::NoAction
Description: No additional action is taken.

Enumerator: wmx3Api::Config::SlaveDesyncType::ServoOff
Description: A servo off signal is sent to the slave axis.

Enumerator: wmx3Api::Config::SlaveDesyncType::ResolveSync
Description: Resolve sync control and set the slave axis to Idle state without turning the servo off.
