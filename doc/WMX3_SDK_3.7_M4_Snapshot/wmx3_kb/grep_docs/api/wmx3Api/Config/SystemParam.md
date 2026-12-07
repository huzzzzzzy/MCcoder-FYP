# wmx3Api::Config::SystemParam

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::SystemParam
- SystemParam
- Config_SystemParam
- Config::SystemParam
- feedbackParam
- homeParam
- limitParam
- motionParam
- alarmParam
- syncParam
- flightRecorderParam
- emergencyStopParam

Source pages:
- classwmx3_api_1_1_config_1_1_system_param.html
- classwmx3_api_1_1_config_1_1_system_param.html

Qualified members:
- wmx3Api::Config::SystemParam::flightRecorderParam :: FlightRecorderParam flightRecorderParam
- wmx3Api::Config::SystemParam::emergencyStopParam :: EmergencyStopParam emergencyStopParam

## Overview

This class contains system parameters for the entire system. See Parameters for a description of each parameter.

## Data members

Data member: FeedbackParam feedbackParam [ constants::maxAxes ]
Description: Feedback parameters for all axes.

Data member: HomeParam homeParam [ constants::maxAxes ]
Description: Home parameters for all axes.

Data member: LimitParam limitParam [ constants::maxAxes ]
Description: Limit parameters for all axes.

Data member: MotionParam motionParam [ constants::maxAxes ]
Description: Motion parameters for all axes.

Data member: AlarmParam alarmParam [ constants::maxAxes ]
Description: Alarm parameters for all axes.

Data member: SyncParam syncParam [ constants::maxAxes ]
Description: Sync parameters for all axes.

Data member: FlightRecorderParam flightRecorderParam
Description: Flight recorder parameters for the system.

Data member: EmergencyStopParam emergencyStopParam
Description: Emergency stop parameters for the system.
