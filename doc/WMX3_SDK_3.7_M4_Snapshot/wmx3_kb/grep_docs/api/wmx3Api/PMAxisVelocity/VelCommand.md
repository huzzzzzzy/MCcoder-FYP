# wmx3Api::PMAxisVelocity::VelCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::PMAxisVelocity
Manual version: 3.6u1

Aliases:
- wmx3Api::PMAxisVelocity::VelCommand
- VelCommand
- axis
- vel
- acc
- dec

Source pages:
- classwmx3_api_1_1_p_m_axis_velocity_1_1_vel_command.html
- classwmx3_api_1_1_p_m_axis_velocity_1_1_vel_command.html

Qualified members:
- wmx3Api::PMAxisVelocity::VelCommand::axis :: int axis
- wmx3Api::PMAxisVelocity::VelCommand::vel :: long vel
- wmx3Api::PMAxisVelocity::VelCommand::acc :: long acc
- wmx3Api::PMAxisVelocity::VelCommand::dec :: long dec

## Overview

This class contains data for a velocity command.

## Data members

Data member: int axis
Description: The axis of the motion command.

Data member: long vel
Description: The velocity of the motion command, in pulses per second.

Data member: long acc
Description: The acceleration of the motion command, in pulses per second^2.

Data member: long dec
Description: The deceleration of the motion command, in pulses per second^2.
