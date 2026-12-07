# wmx3Api::Velocity::TriggerVelCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Velocity
Manual version: 3.6u1

Aliases:
- wmx3Api::Velocity::TriggerVelCommand
- TriggerVelCommand
- Velocity_TriggerVelCommand
- Velocity::TriggerVelCommand
- axis
- profile
- trigger

Source pages:
- classwmx3_api_1_1_velocity_1_1_trigger_vel_command.html
- classwmx3_api_1_1_velocity_1_1_trigger_vel_command.html

Qualified members:
- wmx3Api::Velocity::TriggerVelCommand::axis :: int axis
- wmx3Api::Velocity::TriggerVelCommand::profile :: Profile profile
- wmx3Api::Velocity::TriggerVelCommand::trigger :: Trigger trigger

## Overview

This class contains data for a triggered velocity command.

## Data members

Data member: int axis
Description: The axis of the motion command.

Data member: Profile profile
Description: The profile of the motion command. The velocity value is the target velocity, and can be specified a value between -(2^38-1) = -274877906943 and 2^38-1 = 274877906943.

Data member: Trigger trigger
Description: The trigger condition of the motion command.
