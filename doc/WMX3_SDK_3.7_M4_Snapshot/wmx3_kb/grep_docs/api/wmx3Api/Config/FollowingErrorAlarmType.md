# wmx3Api::Config::FollowingErrorAlarmType

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::FollowingErrorAlarmType
- FollowingErrorAlarmType
- Config_FollowingErrorAlarmType
- Config::FollowingErrorAlarmType
- NoAction
- QuickStop

Source pages:
- classwmx3_api_1_1_config_1_1_following_error_alarm_type.html
- classwmx3_api_1_1_config_1_1_following_error_alarm_type.html

Enum values:
- wmx3Api::Config::FollowingErrorAlarmType::NoAction
- wmx3Api::Config::FollowingErrorAlarmType::QuickStop

## Overview

This enumerator class enumerates the actions to take when a following error alarm occurs (when the difference between the position command and feedback exceeds a set value).

## Enumerator documentation

Enumerator: wmx3Api::Config::FollowingErrorAlarmType::NoAction
Description: The following error alarm will be disabled and never be triggered.

Enumerator: wmx3Api::Config::FollowingErrorAlarmType::QuickStop
Description: The axis will decelerate to a stop at the deceleration set in Quick Stop Dec . The axis will not accept new commands until the following error alarm is cleared.
