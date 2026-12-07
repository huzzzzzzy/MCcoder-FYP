# wmx3Api::Motion::ThroughAndEnd3DCircularIntplCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::ThroughAndEnd3DCircularIntplCommand
- ThroughAndEnd3DCircularIntplCommand
- Motion_ThroughAndEnd3DCircularIntplCommand
- Motion::ThroughAndEnd3DCircularIntplCommand
- axis
- throughPos
- endPos
- profile

Source pages:
- classwmx3_api_1_1_motion_1_1_through_and_end3_d_circular_intpl_command.html
- classwmx3_api_1_1_motion_1_1_through_and_end3_d_circular_intpl_command.html

Qualified members:
- wmx3Api::Motion::ThroughAndEnd3DCircularIntplCommand::profile :: Profile profile

## Overview

This class contains data for a three-dimensional circular interpolation motion command that is specified by the through and end positions.

## Data members

Data member: int axis [3]
Description: The axes of the motion command.

Data member: double throughPos [3]
Description: The through position of the motion command. The through position must be at least 1e-6 user units away from the start position and end position.

Data member: double endPos [3]
Description: The end position of the motion command. The end position must be at least 1e-6 user units away from the start position and through position.

Data member: Profile profile
Description: The profile of the motion command. The circular interpolation path will follow this profile.
