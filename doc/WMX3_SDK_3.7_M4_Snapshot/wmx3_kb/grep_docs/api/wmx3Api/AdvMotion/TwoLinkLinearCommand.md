# wmx3Api::AdvMotion::TwoLinkLinearCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::TwoLinkLinearCommand
- TwoLinkLinearCommand
- AdvMotion_TwoLinkLinearCommand
- AdvMotion::TwoLinkLinearCommand
- axis
- target
- masterProfile
- L1
- L2
- Lzero
- Lpolarity
- Rspan
- Rzero
- specifyTargetInRotaryCoordinates

Source pages:
- classwmx3_api_1_1_adv_motion_1_1_two_link_linear_command.html
- classwmx3_api_1_1_adv_motion_1_1_two_link_linear_command.html

Qualified members:
- wmx3Api::AdvMotion::TwoLinkLinearCommand::axis :: int axis
- wmx3Api::AdvMotion::TwoLinkLinearCommand::target :: double target
- wmx3Api::AdvMotion::TwoLinkLinearCommand::masterProfile :: Profile masterProfile
- wmx3Api::AdvMotion::TwoLinkLinearCommand::L1 :: double L1
- wmx3Api::AdvMotion::TwoLinkLinearCommand::L2 :: double L2
- wmx3Api::AdvMotion::TwoLinkLinearCommand::Lzero :: double Lzero
- wmx3Api::AdvMotion::TwoLinkLinearCommand::Lpolarity :: int Lpolarity
- wmx3Api::AdvMotion::TwoLinkLinearCommand::Rspan :: double Rspan
- wmx3Api::AdvMotion::TwoLinkLinearCommand::Rzero :: double Rzero
- wmx3Api::AdvMotion::TwoLinkLinearCommand::specifyTargetInRotaryCoordinates :: unsigned char specifyTargetInRotaryCoordinates

## Overview

This class contains data for a two link motion command for a linear axis.

## Data members

Data member: int axis
Description: The slave/linear axis to command.

Data member: double target
Description: The target position to move the slave/linear axis to. If the specifyTargetInRotaryCoordinates parameter is set to 1, this is the target position to move the master/rotary axis to (the slave axis will follow the master axis).

Data member: Profile masterProfile
Description: The profile of the master/rotary axis. The motion of the master axis will follow these profile parameters.

Data member: double L1
Description: The length of the first link, in the user units of the slave/linear axis.

Data member: double L2
Description: The length of the second link, in the user units of slave/linear axis.

Data member: double Lzero
Description: The position along the linear axis where the rotary axis is located.

Data member: int Lpolarity
Description: The polarity of the linear axis (0 or 1 for normal, -1 for reverse).

Data member: double Rspan
Description: The number of units in one rotation of the rotary axis.

Data member: double Rzero
Description: The position of the rotary axis when the first and second links are outstretched and the linear axis position is farthest away from the rotary axis.

Data member: unsigned char specifyTargetInRotaryCoordinates
Description: If set to 1, the target position is specified for the master/rotary axis instead of the slave/linear axis.
