# wmx3Api::AdvMotion::CoordinatedJerkRatioPosCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::CoordinatedJerkRatioPosCommand
- CoordinatedJerkRatioPosCommand
- AdvMotion_CoordinatedJerkRatioPosCommand
- AdvMotion::CoordinatedJerkRatioPosCommand
- posCommand
- followerAxisCount
- followerAxis
- followerAxisTarget
- followerAxisAcc
- followerAxisJerkAccRatio

Source pages:
- classwmx3_api_1_1_adv_motion_1_1_coordinated_jerk_ratio_pos_command.html
- classwmx3_api_1_1_adv_motion_1_1_coordinated_jerk_ratio_pos_command.html

Qualified members:
- wmx3Api::AdvMotion::CoordinatedJerkRatioPosCommand::posCommand :: PosCommand posCommand
- wmx3Api::AdvMotion::CoordinatedJerkRatioPosCommand::followerAxisCount :: int followerAxisCount

## Overview

This class contains data for a coordinated position command with two or more axes.

## Data members

Data member: PosCommand posCommand
Description: The position command of the first axis.

Data member: int followerAxisCount
Description: The number of follower axes. This value must be between 0 and maxAxes - 1.

Data member: int followerAxis [ constants::maxAxes ]
Description: The axis numbers of the follower axes. The first followerAxisCount indices should contain the axis numbers.

Data member: double followerAxisTarget [ constants::maxAxes ]
Description: The target positions of the follower axes. The first followerAxisCount indices should contain the target positions.

Data member: double followerAxisAcc [ constants::maxAxes ]
Description: The accelerations of the follower axes. The first followerAxisCount indices should contain the accelerations.

Data member: double followerAxisJerkAccRatio [ constants::maxAxes ]
Description: The jerk ratios of the follower axes. The first followerAxisCount indices should contain the jerk ratios.
