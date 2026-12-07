# wmx3Api::PMAxisMotion::PosCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::PMAxisMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::PMAxisMotion::PosCommand
- PosCommand
- axis
- target
- vel
- acc
- dec

Source pages:
- classwmx3_api_1_1_p_m_axis_motion_1_1_pos_command.html
- classwmx3_api_1_1_p_m_axis_motion_1_1_pos_command.html

Qualified members:
- wmx3Api::PMAxisMotion::PosCommand::axis :: int axis
- wmx3Api::PMAxisMotion::PosCommand::target :: long target
- wmx3Api::PMAxisMotion::PosCommand::vel :: long vel
- wmx3Api::PMAxisMotion::PosCommand::acc :: long acc
- wmx3Api::PMAxisMotion::PosCommand::dec :: long dec

## Overview

This class contains data for a position command.

## Data members

Data member: int axis
Description: The axis of the motion command.

Data member: long target
Description: The target position of the motion command.

Data member: long vel
Description: The speed of motion command, in units of pulses per second.

Data member: long acc
Description: The acceleration of motion command, in units of pulses per second^2.

Data member: long dec
Description: The deceleration of motion command, in units of pulses per second^2.
