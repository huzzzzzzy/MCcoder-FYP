# wmx3Api::Motion::LengthAndEndCircularIntplCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::LengthAndEndCircularIntplCommand
- LengthAndEndCircularIntplCommand
- Motion_LengthAndEndCircularIntplCommand
- Motion::LengthAndEndCircularIntplCommand
- axis
- arcLengthDegree
- clockwise
- endPos
- profile

Source pages:
- classwmx3_api_1_1_motion_1_1_length_and_end_circular_intpl_command.html
- classwmx3_api_1_1_motion_1_1_length_and_end_circular_intpl_command.html

Qualified members:
- wmx3Api::Motion::LengthAndEndCircularIntplCommand::arcLengthDegree :: double arcLengthDegree
- wmx3Api::Motion::LengthAndEndCircularIntplCommand::clockwise :: unsigned char clockwise
- wmx3Api::Motion::LengthAndEndCircularIntplCommand::profile :: Profile profile

## Overview

This class contains data for a circular interpolation motion command that is specified by the end position and arc length.

## Data members

Data member: int axis [2]
Description: The axes of the motion command.

Data member: double arcLengthDegree
Description: The arc length of the motion command in degrees.

Data member: unsigned char clockwise
Description: If set to 0, a positive arcLengthDegree will result in motion in the counterclockwise direction. If set to 1, a positive arcLengthDegree will result in motion in the clockwise direction.

Data member: double endPos [2]
Description: The end position of the motion command, in the dimensions specified in axis . The end position must be at least 1e-6 user units away from the start position.

Data member: Profile profile
Description: The profile of the motion command. The circular interpolation path will follow this profile.
