# wmx3Api::Motion::PosToJogCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::PosToJogCommand
- PosToJogCommand
- Motion_PosToJogCommand
- Motion::PosToJogCommand
- axis
- target
- unsignedVelocity
- posProfile
- jogProfile
- trigger

Source pages:
- classwmx3_api_1_1_motion_1_1_pos_to_jog_command.html
- classwmx3_api_1_1_motion_1_1_pos_to_jog_command.html

Qualified members:
- wmx3Api::Motion::PosToJogCommand::axis :: int axis
- wmx3Api::Motion::PosToJogCommand::target :: double target
- wmx3Api::Motion::PosToJogCommand::unsignedVelocity :: unsigned char unsignedVelocity
- wmx3Api::Motion::PosToJogCommand::posProfile :: Profile posProfile
- wmx3Api::Motion::PosToJogCommand::jogProfile :: Profile jogProfile
- wmx3Api::Motion::PosToJogCommand::trigger :: Trigger trigger

## Overview

This class contains data for a position to jog command.

## Data members

Data member: int axis
Description: The axis of the motion command.

Data member: double target
Description: The target position of the position command.

Data member: unsigned char unsignedVelocity
Description: When set to 1, the velocity of the jog motion will be considered unsigned, and the direction of the jog motion will depend on the direction of the position motion. When set to 0, the velocity of the jog motion will be signed.

Data member: Profile posProfile
Description: The profile of the position command.

Data member: Profile jogProfile
Description: The profile of the jog command. The velocity value is the target velocity, and can be specified a value between -(2^38-1) = -274877906943 and 2^38-1 = 274877906943.

Data member: Trigger trigger
Description: The trigger condition of the jog command.
