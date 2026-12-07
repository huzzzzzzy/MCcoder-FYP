# wmx3Api::Velocity::VelCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Velocity
Manual version: 3.6u1

Aliases:
- wmx3Api::Velocity::VelCommand
- VelCommand
- Velocity_VelCommand
- Velocity::VelCommand
- axis
- profile

Source pages:
- classwmx3_api_1_1_velocity_1_1_vel_command.html
- classwmx3_api_1_1_velocity_1_1_vel_command.html

Qualified members:
- wmx3Api::Velocity::VelCommand::axis :: int axis
- wmx3Api::Velocity::VelCommand::profile :: Profile profile

## Overview

This class contains data for a velocity command.

## Data members

Data member: int axis
Description: The axis of the motion command.

Data member: Profile profile
Description: The profile of the motion command. The velocity value is the target velocity, and can be specified a value between -(2^38-1) = -274877906943 and 2^38-1 = 274877906943.
