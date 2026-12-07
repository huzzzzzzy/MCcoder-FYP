# wmx3Api::Motion::HelicalIntplCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::HelicalIntplCommand
- HelicalIntplCommand
- Motion_HelicalIntplCommand
- Motion::HelicalIntplCommand
- axis
- zAxis
- centerPos
- zEndPos
- arcLengthDegree
- clockwise
- helicalProfileType
- profile

Source pages:
- classwmx3_api_1_1_motion_1_1_helical_intpl_command.html
- classwmx3_api_1_1_motion_1_1_helical_intpl_command.html

Qualified members:
- wmx3Api::Motion::HelicalIntplCommand::zAxis :: int zAxis
- wmx3Api::Motion::HelicalIntplCommand::zEndPos :: double zEndPos
- wmx3Api::Motion::HelicalIntplCommand::arcLengthDegree :: double arcLengthDegree
- wmx3Api::Motion::HelicalIntplCommand::clockwise :: unsigned char clockwise
- wmx3Api::Motion::HelicalIntplCommand::helicalProfileType :: HelicalIntplProfileType::T helicalProfileType
- wmx3Api::Motion::HelicalIntplCommand::profile :: Profile profile

## Overview

This class contains data for a helical interpolation motion command. A helical interpolation combines a circular interpolation with a linear interpolation so that the resulting motion is a three-dimensional helix. The helix is defined by
the center position and arc length of the circular interpolation and the end position of the linear interpolation. The linear interpolation must be along only one axis, and the circular interpolation must be along two other axes.

## Data members

Data member: int axis [2]
Description: The two axes that will execute the circular motion of the helix.

Data member: int zAxis
Description: The axis that will execute the linear motion of the helix.

Data member: double centerPos [2]
Description: The center position of the circular motion, in the dimensions specified in axis . The center position must be at least 1e-6 user units away from the start position.

Data member: double zEndPos
Description: The end position of the linear motion.

Data member: double arcLengthDegree
Description: The arc length of the motion in degrees.

Data member: unsigned char clockwise
Description: If set to 0, a positive arcLengthDegree will result in motion in the counterclockwise direction. If set to 1, a positive arcLengthDegree will result in motion in the clockwise direction. The circular motion will rotate in the
direction set by this value, and is not affected by the direction of the linear motion.

Data member: HelicalIntplProfileType::T helicalProfileType
Description: This value determines which axes the profile is specified for. See HelicalIntplProfileType for more information regarding the available options.

Data member: Profile profile
Description: The profile of the motion command. The helicalProfileType determines which axes this profile is applied to.
