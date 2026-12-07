# wmx3Api::Config::ProhibitOvertravelType

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::ProhibitOvertravelType
- ProhibitOvertravelType
- Config_ProhibitOvertravelType
- Config::ProhibitOvertravelType
- Disabled
- ChangeDeceleration
- ChangeInitialVelocity

Source pages:
- classwmx3_api_1_1_config_1_1_prohibit_overtravel_type.html
- classwmx3_api_1_1_config_1_1_prohibit_overtravel_type.html

Enum values:
- wmx3Api::Config::ProhibitOvertravelType::Disabled
- wmx3Api::Config::ProhibitOvertravelType::ChangeDeceleration
- wmx3Api::Config::ProhibitOvertravelType::ChangeInitialVelocity

## Overview

This enumerator class enumerates the prohibit overtravel types. Depending on this parameter, profile parameters (such as velocity, deceleration, etc.) may be changed from the specified values to prevent overtravel beyond the target
position.

## Enumerator documentation

Enumerator: wmx3Api::Config::ProhibitOvertravelType::Disabled
Description: Prohibit overtravel is disabled. Profile parameters will not be changed from the specified values, even if it will cause the axis to travel beyond the target position.

Enumerator: wmx3Api::Config::ProhibitOvertravelType::ChangeDeceleration
Description: The deceleration will be increased from the specified value to prevent the axis from overtraveling beyond the target position. The increase in deceleration will be the minimum possible to prevent overtravel.

Enumerator: wmx3Api::Config::ProhibitOvertravelType::ChangeInitialVelocity
Description: The initial velocity will be decreased to prevent the axis from overtraveling beyond the target position. This can cause the axis velocity to suddenly drop when executing override commands that would cause overtravel.
