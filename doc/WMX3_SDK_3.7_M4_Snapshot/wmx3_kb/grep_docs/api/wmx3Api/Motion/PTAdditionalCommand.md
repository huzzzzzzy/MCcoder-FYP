# wmx3Api::Motion::PTAdditionalCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::PTAdditionalCommand
- PTAdditionalCommand
- Motion_PTAdditionalCommand
- Motion::PTAdditionalCommand
- pointCount
- points

Source pages:
- classwmx3_api_1_1_motion_1_1_p_t_additional_command.html
- classwmx3_api_1_1_motion_1_1_p_t_additional_command.html

Qualified members:
- wmx3Api::Motion::PTAdditionalCommand::pointCount :: unsigned int pointCount

## Overview

This class contains additional PT (Position-Time) point data.

## Data members

Data member: unsigned int pointCount
Description: The number of points in the PT motion command.

Data member: PTPoint points [ constants::maxPvtAppendPoints ]
Description: The points that define the PT motion command.
