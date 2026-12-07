# wmx3Api::Velocity::TriggerTimedVelCommand

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: type
Owner: wmx3Api::Velocity

Aliases:
- wmx3Api::Velocity::TriggerTimedVelCommand
- TriggerTimedVelCommand
- axis
- runTimeMilliseconds
- profile
- trigger

Source pages:
- classwmx3_api_1_1_velocity_1_1_trigger_timed_vel_command.html
- classwmx3_api_1_1_velocity_1_1_trigger_timed_vel_command.html

Qualified members:
- wmx3Api::Velocity::TriggerTimedVelCommand::axis :: int axis
- wmx3Api::Velocity::TriggerTimedVelCommand::runTimeMilliseconds :: double runTimeMilliseconds
- wmx3Api::Velocity::TriggerTimedVelCommand::profile :: Profile profile
- wmx3Api::Velocity::TriggerTimedVelCommand::trigger :: Trigger trigger

## Overview

This class contains data for a triggered timed velocity command.

## Data members

Data member: int axis
Description: The axis of the motion command.

Data member: double runTimeMilliseconds
Description: The run time of the motion command in units of milliseconds.

Data member: Profile profile
Description: The profile of the motion command. The velocity value is the target velocity, and can be specified a value between -(2^38-1) = -274877906943 and 2^38-1 = 274877906943.

Data member: Trigger trigger
Description: The trigger condition of the motion command.
