# wmx3Api::Motion::PVTIntplCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::PVTIntplCommand
- PVTIntplCommand
- Motion_PVTIntplCommand
- Motion::PVTIntplCommand
- axisCount
- axis
- pointCount
- points

Source pages:
- classwmx3_api_1_1_motion_1_1_p_v_t_intpl_command.html
- classwmx3_api_1_1_motion_1_1_p_v_t_intpl_command.html

Qualified members:
- wmx3Api::Motion::PVTIntplCommand::axisCount :: unsigned int axisCount

## Overview

This class contains data for a PVT (Position-Velocity-Time) interpolation command for multiple axes.

## Data members

Data member: unsigned int axisCount
Description: The number of axes of the motion command.

Data member: int axis [ constants::maxPvtInterpolateAxes ]
Description: The axes of the motion command.

Data member: unsigned int pointCount [ constants::maxPvtInterpolateAxes ]
Description: The number of points in the PVT motion command for each axis.

Data member: PVTPoint points [ constants::maxPvtInterpolateAxes ][ constants::maxPvtInterpolateAppendPoints ]
Description: The points that define the PVT motion command for each axis.
