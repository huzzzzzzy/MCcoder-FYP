# wmx3Api::Config::VelocityMonitorSource

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::VelocityMonitorSource
- VelocityMonitorSource
- Config_VelocityMonitorSource
- Config::VelocityMonitorSource
- UseVelocityFeedback
- CalculateFromPositionFeedback

Source pages:
- classwmx3_api_1_1_config_1_1_velocity_monitor_source.html
- classwmx3_api_1_1_config_1_1_velocity_monitor_source.html

Enum values:
- wmx3Api::Config::VelocityMonitorSource::UseVelocityFeedback
- wmx3Api::Config::VelocityMonitorSource::CalculateFromPositionFeedback

## Overview

This enumerator class specifies the source for the actual velocity status.

## Enumerator documentation

Enumerator: wmx3Api::Config::VelocityMonitorSource::UseVelocityFeedback
Description: The actual velocity status is calculated from velocity feedback from the servo. If the configuration is such that the servo does not return velocity feedback, then the actual velocity status is calculated from the position
feedback instead.

Enumerator: wmx3Api::Config::VelocityMonitorSource::CalculateFromPositionFeedback
Description: The actual velocity status is calculated from the position feedback. A weighted average of the position feedback over several cycles is used to calculate the actual velocity status.
