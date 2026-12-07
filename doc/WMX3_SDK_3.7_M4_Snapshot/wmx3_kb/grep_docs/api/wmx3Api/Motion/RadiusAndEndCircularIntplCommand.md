# wmx3Api::Motion::RadiusAndEndCircularIntplCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::RadiusAndEndCircularIntplCommand
- RadiusAndEndCircularIntplCommand
- Motion_RadiusAndEndCircularIntplCommand
- Motion::RadiusAndEndCircularIntplCommand
- axis
- radius
- clockwise
- endPos
- profile

Source pages:
- classwmx3_api_1_1_motion_1_1_radius_and_end_circular_intpl_command.html
- classwmx3_api_1_1_motion_1_1_radius_and_end_circular_intpl_command.html

Qualified members:
- wmx3Api::Motion::RadiusAndEndCircularIntplCommand::radius :: double radius
- wmx3Api::Motion::RadiusAndEndCircularIntplCommand::clockwise :: unsigned char clockwise
- wmx3Api::Motion::RadiusAndEndCircularIntplCommand::profile :: Profile profile

## Overview

This class contains data for a circular interpolation motion command that is specified by the end position and arc radius.

## Data members

Data member: int axis [2]
Description: The axes of the motion command.

Data member: double radius
Description: The radius of the arc. A positive radius generates an arc of equal to or less than 180 degrees. A negative radius generates an arc of equal to or greater than 180 degrees. A radius with an absolute value smaller than half the
distance to the end point generates an arc of 180 degrees.

Data member: unsigned char clockwise
Description: If 0, the arc will rotate in the counterclockwise direction. If 1, the arc will rotate in the clockwise direction.

Data member: double endPos [2]
Description: The end position of the motion command, in the dimensions specified in axis . The end position must be at least 1e-6 user units away from the start position.

Data member: Profile profile
Description: The profile of the motion command. The circular interpolation path will follow this profile.
