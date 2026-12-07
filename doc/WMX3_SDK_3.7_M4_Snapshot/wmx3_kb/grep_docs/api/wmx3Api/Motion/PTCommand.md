# wmx3Api::Motion::PTCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::PTCommand
- PTCommand
- Motion_PTCommand
- Motion::PTCommand
- axis
- pointCount
- points

Source pages:
- classwmx3_api_1_1_motion_1_1_p_t_command.html
- classwmx3_api_1_1_motion_1_1_p_t_command.html

Qualified members:
- wmx3Api::Motion::PTCommand::axis :: int axis
- wmx3Api::Motion::PTCommand::pointCount :: unsigned int pointCount

## Overview

This class contains data for a PT (Position-Time) command.

## Data members

Data member: int axis
Description: The axis of the motion command.

Data member: unsigned int pointCount
Description: The number of points in the PT motion command.

Data member: PTPoint points [ constants::maxPvtAppendPoints ]
Description: The points that define the PT motion command.
