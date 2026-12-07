# wmx3Api::Motion::TimedJogCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::TimedJogCommand
- TimedJogCommand
- Motion_TimedJogCommand
- Motion::TimedJogCommand
- axis
- runTimeMilliseconds
- profile

Source pages:
- classwmx3_api_1_1_motion_1_1_timed_jog_command.html
- classwmx3_api_1_1_motion_1_1_timed_jog_command.html

Qualified members:
- wmx3Api::Motion::TimedJogCommand::axis :: int axis
- wmx3Api::Motion::TimedJogCommand::runTimeMilliseconds :: double runTimeMilliseconds
- wmx3Api::Motion::TimedJogCommand::profile :: Profile profile

## Overview

This class contains data for a timed jog command.

## Data members

Data member: int axis
Description: The axis of the motion command.

Data member: double runTimeMilliseconds
Description: The run time of the motion command in milliseconds. This is the time that the axis moves at the specified velocity.

Data member: Profile profile
Description: The profile of the motion command. The velocity value is the target velocity, and can be specified a value between -(2^38-1) = -274877906943 and 2^38-1 = 274877906943.
