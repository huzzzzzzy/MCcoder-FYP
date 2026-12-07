# wmx3Api::Motion::PVTCommand

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: type
Owner: wmx3Api::Motion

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
