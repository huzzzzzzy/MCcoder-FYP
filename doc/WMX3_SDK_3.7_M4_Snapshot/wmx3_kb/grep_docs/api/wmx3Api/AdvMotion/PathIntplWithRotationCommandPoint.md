# wmx3Api::AdvMotion::PathIntplWithRotationCommandPoint

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::PathIntplWithRotationCommandPoint
- PathIntplWithRotationCommandPoint
- AdvMotion_PathIntplWithRotationCommandPoint
- AdvMotion::PathIntplWithRotationCommandPoint
- type
- profile
- direction
- target
- centerPos
- autoSmoothRadius
- zAxisTarget
- useLocalCenterOfRotation
- localCenterOfRotationDirection
- localCenterOfRotation

Source pages:
- classwmx3_api_1_1_adv_motion_1_1_path_intpl_with_rotation_command_point.html
- classwmx3_api_1_1_adv_motion_1_1_path_intpl_with_rotation_command_point.html

Qualified members:
- wmx3Api::AdvMotion::PathIntplWithRotationCommandPoint::type :: PathIntplSegmentType::T type
- wmx3Api::AdvMotion::PathIntplWithRotationCommandPoint::profile :: Profile profile
- wmx3Api::AdvMotion::PathIntplWithRotationCommandPoint::direction :: char direction
- wmx3Api::AdvMotion::PathIntplWithRotationCommandPoint::autoSmoothRadius :: double autoSmoothRadius
- wmx3Api::AdvMotion::PathIntplWithRotationCommandPoint::zAxisTarget :: double zAxisTarget
- wmx3Api::AdvMotion::PathIntplWithRotationCommandPoint::useLocalCenterOfRotation :: char useLocalCenterOfRotation
- wmx3Api::AdvMotion::PathIntplWithRotationCommandPoint::localCenterOfRotationDirection :: char localCenterOfRotationDirection

## Overview

This class contains data for one point in the path interpolation with rotation motion command.

## Data members

Data member: PathIntplSegmentType::T type
Description: The segment type of this point. The segment type determines whether this point is a linear or circular interpolation.

Data member: Profile profile
Description: The profile for this point. If the enableConstProfile parameter is set to 1, only the profile for the first point is used.

Data member: char direction
Description: For circular interpolation segments, 1 for counterclockwise and -1 for clockwise motion. This value should be specified in the indices for which type is Circular .

Data member: double target [ constants::maxPathInterpolateDimensions ]
Description: The target positions for the X and Y axes.

Data member: double centerPos [ constants::maxPathInterpolateDimensions ]
Description: The X and Y axis center positions for circular interpolation segments. This value should be specified in the indices for which type is Circular .

Data member: double autoSmoothRadius
Description: The distance along the linear interpolation to replace with a circular interpolation if enableAutoSmooth is set to 1. If either linear interpolation is shorter than this value, this value will be reduced to equal the shorter of
the two linear interpolations.

Data member: double zAxisTarget
Description: The target position for the Z axis, if the enableZAxis parameter is set to 1.

Data member: char useLocalCenterOfRotation
Description: If this value is set to 1 and the enableLocalCenterOfRotation option is set to 1, during the execution of this segment, the rotational axis will face perpendicular to the vector from the current X and Y axis positions to the
localCenterOfRotation of this segment. If this value is set to 0, the rotational axis will face in the direction of motion during the execution of this segment. This value has no effect if the enableLocalCenterOfRotation option is set to 0.

Data member: char localCenterOfRotationDirection
Description: If useLocalCenterOfRotation is set to 1 for this segment and the enableLocalCenterOfRotation option is set to 1 for the path, this value is used to specify whether the path travels around the local center of rotation in the
clockwise direction or counterclockwise direction. Specifying 1 for this value indicates motion in the counterclockwise direction and specifying -1 for this value indicates motion in the clockwise direction. Specifying the incorrect
direction will cause the rotational axis to face the opposite direction when executing this segment. This value has no effect if the useLocalCenterOfRotation value is set to 0 for this segment or the enableLocalCenterOfRotation option is
set to 0 for this path.

Data member: double localCenterOfRotation [ constants::maxPathInterpolateDimensions ]
Description: If useLocalCenterOfRotation is set to 1 for this segment and the enableLocalCenterOfRotation option is set to 1 for the path, this value is used to specify the local center of rotation for this segment. During the execution of
this segment, the rotational axis will face perpendicular to the vector from the current X and Y positions to this position. This value has no effect if the useLocalCenterOfRotation value is set to 0 for this segment or the
enableLocalCenterOfRotation option is set to 0 for this path.

## SDK 3.7 项目用法

- [path](../../../guide/sdk37-compat/path.md)
