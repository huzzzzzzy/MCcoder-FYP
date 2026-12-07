# wmx3Api::Motion::PVTIntplAdditionalCommand

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: type
Owner: wmx3Api::Motion

Aliases:
- wmx3Api::Motion::PVTIntplAdditionalCommand
- PVTIntplAdditionalCommand
- Motion_PVTIntplAdditionalCommand
- Motion::PVTIntplAdditionalCommand
- pointCount
- points

Source pages:
- classwmx3_api_1_1_motion_1_1_p_v_t_intpl_additional_command.html
- classwmx3_api_1_1_motion_1_1_p_v_t_intpl_additional_command.html

## Overview

This class contains data for additional PVT (Position-Velocity-Time) interpolation point data for multiple axes.

## Data members

Data member: unsigned int pointCount [ constants::maxPvtInterpolateAxes ]
Description: The number of points in the PVT motion command for each axis.

Data member: PVTPoint points [ constants::maxPvtInterpolateAxes ][ constants::maxPvtInterpolateAppendPoints ]
Description: The points that define the PVT motion command for each axis.
