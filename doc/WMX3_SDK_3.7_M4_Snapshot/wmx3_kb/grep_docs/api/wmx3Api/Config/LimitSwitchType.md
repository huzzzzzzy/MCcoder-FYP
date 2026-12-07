# wmx3Api::Config::LimitSwitchType

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::LimitSwitchType
- LimitSwitchType
- Config_LimitSwitchType
- Config::LimitSwitchType
- C++ : None -> Python : PyNone
- None
- ServoOff
- DecServoOff
- Dec
- SlowDecServoOff
- SlowDec
- SeparatePositiveLSNegativeLS

Source pages:
- classwmx3_api_1_1_config_1_1_limit_switch_type.html
- classwmx3_api_1_1_config_1_1_limit_switch_type.html

Enum values:
- wmx3Api::Config::LimitSwitchType::None
- wmx3Api::Config::LimitSwitchType::ServoOff
- wmx3Api::Config::LimitSwitchType::DecServoOff
- wmx3Api::Config::LimitSwitchType::Dec
- wmx3Api::Config::LimitSwitchType::SlowDecServoOff
- wmx3Api::Config::LimitSwitchType::SlowDec
- wmx3Api::Config::LimitSwitchType::SeparatePositiveLSNegativeLS

## Overview

This enumerator class enumerates the limit switch types. The limit switch type determines the action to take when the limit switch of an axis is triggered.

## Enumerator documentation

Enumerator: wmx3Api::Config::LimitSwitchType::None
Description: No action is taken when the limit switch is triggered. The servo may still perform some action (such as generate an amp alarm) depending on its settings.

Enumerator: wmx3Api::Config::LimitSwitchType::ServoOff
Description: A servo off signal is sent to the axis.

Enumerator: wmx3Api::Config::LimitSwitchType::DecServoOff
Description: The axis will decelerate to a stop at the limit switch deceleration rate, and then a servo off signal will be sent to the axis.

Enumerator: wmx3Api::Config::LimitSwitchType::Dec
Description: The axis will decelerate to a stop at the limit switch deceleration rate.

Enumerator: wmx3Api::Config::LimitSwitchType::SlowDecServoOff
Description: The axis will decelerate to a stop at the limit switch slow deceleration rate, and then a servo off signal will be sent to the axis.

Enumerator: wmx3Api::Config::LimitSwitchType::SlowDec
Description: The axis will decelerate to a stop at the limit switch slow deceleration rate.

Enumerator: wmx3Api::Config::LimitSwitchType::SeparatePositiveLSNegativeLS
Description: A different limit switch type will be specified for the positive limit switch and the negative limit switch.
