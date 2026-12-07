# wmx3Api::Motion::TriggerJogCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::TriggerJogCommand
- TriggerJogCommand
- Motion_TriggerJogCommand
- Motion::TriggerJogCommand
- axis
- profile
- trigger

Source pages:
- classwmx3_api_1_1_motion_1_1_trigger_jog_command.html
- classwmx3_api_1_1_motion_1_1_trigger_jog_command.html

Qualified members:
- wmx3Api::Motion::TriggerJogCommand::axis :: int axis
- wmx3Api::Motion::TriggerJogCommand::profile :: Profile profile
- wmx3Api::Motion::TriggerJogCommand::trigger :: Trigger trigger

## Overview

This class contains data for a triggered jog command.

## Data members

Data member: int axis
Description: The axis of the motion command.

Data member: Profile profile
Description: The profile of the motion command. The velocity value is the target velocity, and can be specified a value between -(2^38-1) = -274877906943 and 2^38-1 = 274877906943.

Data member: Trigger trigger
Description: The trigger condition of the motion command.
