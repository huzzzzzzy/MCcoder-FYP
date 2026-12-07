# wmx3Api::Motion::PVTCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::PVTCommand
- PVTCommand
- Motion_PVTCommand
- Motion::PVTCommand
- axis
- pointCount
- points

Source pages:
- classwmx3_api_1_1_motion_1_1_p_v_t_command.html
- classwmx3_api_1_1_motion_1_1_p_v_t_command.html

Qualified members:
- wmx3Api::Motion::PVTCommand::axis :: int axis
- wmx3Api::Motion::PVTCommand::pointCount :: unsigned int pointCount

## Overview

This class contains data for a PVT (Position-Velocity-Time) command.

## Data members

Data member: int axis
Description: The axis of the motion command.

Data member: unsigned int pointCount
Description: The number of points in the PVT motion command.

Data member: PVTPoint points [ constants::maxPvtAppendPoints ]
Description: The points that define the PVT motion command.
