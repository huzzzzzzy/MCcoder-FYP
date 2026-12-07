# wmx3Api::AdvMotion::PathIntplWithRotationCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::PathIntplWithRotationCommand
- PathIntplWithRotationCommand
- AdvMotion_PathIntplWithRotationCommand
- AdvMotion::PathIntplWithRotationCommand
- numPoints
- point

Source pages:
- classwmx3_api_1_1_adv_motion_1_1_path_intpl_with_rotation_command.html
- classwmx3_api_1_1_adv_motion_1_1_path_intpl_with_rotation_command.html

Qualified members:
- wmx3Api::AdvMotion::PathIntplWithRotationCommand::numPoints :: unsigned int numPoints

## Overview

This class contains data for a path interpolation with rotation command.

## Data members

Data member: unsigned int numPoints
Description: The number of points (segments) to append to the path interpolation with rotation.

Data member: PathIntplWithRotationCommandPoint point [ constants::maxPathIntplWithRotationAppendPoints ]
Description: An array of PathIntplWithRotationCommandPoint objects that defined the parameters for each point. The first numPoints indices must contain the point parameter data.
