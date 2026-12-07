# wmx3Api::Motion::CenterAndLengthCircularIntplCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::CenterAndLengthCircularIntplCommand
- CenterAndLengthCircularIntplCommand
- Motion_CenterAndLengthCircularIntplCommand
- Motion::CenterAndLengthCircularIntplCommand
- axis
- centerPos
- arcLengthDegree
- clockwise
- profile

Source pages:
- classwmx3_api_1_1_motion_1_1_center_and_length_circular_intpl_command.html
- classwmx3_api_1_1_motion_1_1_center_and_length_circular_intpl_command.html

Qualified members:
- wmx3Api::Motion::CenterAndLengthCircularIntplCommand::arcLengthDegree :: double arcLengthDegree
- wmx3Api::Motion::CenterAndLengthCircularIntplCommand::clockwise :: unsigned char clockwise
- wmx3Api::Motion::CenterAndLengthCircularIntplCommand::profile :: Profile profile

## Overview

This class contains data for a circular interpolation motion command that is specified by the center position and arc length.

## Data members

Data member: int axis [2]
Description: The axes of the motion command.

Data member: double centerPos [2]
Description: The center position of the motion command, in the dimensions specified in axis . The center position must be at least 1e-6 user units away from the start position.

Data member: double arcLengthDegree
Description: The arc length of the motion command in degrees.

Data member: unsigned char clockwise
Description: If set to 0, a positive arcLengthDegree will result in motion in the counterclockwise direction. If set to 1, a positive arcLengthDegree will result in motion in the clockwise direction.

Data member: Profile profile
Description: The profile of the motion command. The circular interpolation path will follow this profile.
