# wmx3Api::Config::VelocityFollowingErrorAlarmType

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::VelocityFollowingErrorAlarmType
- VelocityFollowingErrorAlarmType
- Config_VelocityFollowingErrorAlarmType
- Config::VelocityFollowingErrorAlarmType
- NoAction
- QuickStop
- Warning

Source pages:
- classwmx3_api_1_1_config_1_1_velocity_following_error_alarm_type.html
- classwmx3_api_1_1_config_1_1_velocity_following_error_alarm_type.html

Enum values:
- wmx3Api::Config::VelocityFollowingErrorAlarmType::NoAction
- wmx3Api::Config::VelocityFollowingErrorAlarmType::QuickStop
- wmx3Api::Config::VelocityFollowingErrorAlarmType::Warning

## Overview

This enumerator class enumerates the actions to take when a velocity following error alarm occurs (when the difference between the velocity command and feedback exceeds a set value).

## Enumerator documentation

Enumerator: wmx3Api::Config::VelocityFollowingErrorAlarmType::NoAction
Description: The velocity following error alarm will be disabled and never be triggered.

Enumerator: wmx3Api::Config::VelocityFollowingErrorAlarmType::QuickStop
Description: The axis will decelerate to a stop at the deceleration set in Quick Stop Dec . The axis will not accept new commands until the velocity following error alarm is cleared.

Enumerator: wmx3Api::Config::VelocityFollowingErrorAlarmType::Warning
Description: The axis will trigger a velocity following error alarm, but perform no further action. The axis will continue to accept new commands even while the following error alarm remains on.
