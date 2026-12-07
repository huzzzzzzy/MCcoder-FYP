# wmx3Api::Velocity::VelCommand

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: type
Owner: wmx3Api::Velocity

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
