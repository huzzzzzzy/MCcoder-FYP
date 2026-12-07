# wmx3Api::AdvMotion::CoordinatedPosCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::CoordinatedPosCommand
- CoordinatedPosCommand
- AdvMotion_CoordinatedPosCommand
- AdvMotion::CoordinatedPosCommand
- posCommand
- axis2
- axis2Target
- axis2SmoothRatio

Source pages:
- classwmx3_api_1_1_adv_motion_1_1_coordinated_pos_command.html
- classwmx3_api_1_1_adv_motion_1_1_coordinated_pos_command.html

Qualified members:
- wmx3Api::AdvMotion::CoordinatedPosCommand::posCommand :: PosCommand posCommand
- wmx3Api::AdvMotion::CoordinatedPosCommand::axis2 :: int axis2
- wmx3Api::AdvMotion::CoordinatedPosCommand::axis2Target :: double axis2Target
- wmx3Api::AdvMotion::CoordinatedPosCommand::axis2SmoothRatio :: double axis2SmoothRatio

## Overview

This class contains data for a coordinated position command.

## Data members

Data member: PosCommand posCommand
Description: The position command of the first axis.

Data member: int axis2
Description: The second axis of the motion command.

Data member: double axis2Target
Description: The target position of the second axis.

Data member: double axis2SmoothRatio
Description: The smoothing ratio of the second axis, specified as a value between 0 and 1.
