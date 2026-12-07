# wmx3Api::EStopLevel

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::EStopLevel
- EStopLevel
- Final
- Level1

Source pages:
- classwmx3_api_1_1_e_stop_level.html
- classwmx3_api_1_1_e_stop_level.html

Enum values:
- wmx3Api::EStopLevel::Final
- wmx3Api::EStopLevel::Level1

## Overview

This enumerator class enumerates the emergency stop levels.

## Enumerator documentation

Enumerator: wmx3Api::EStopLevel::Final
Description: Immediately send a servo off signal to all axes.

Enumerator: wmx3Api::EStopLevel::Level1
Description: Command all axes to decelerate to a stop at the E-Stop Dec deceleration. Depending on the E-Stop Level 1 Type parameter, a servo off signal may be sent to each axis after it stops.
