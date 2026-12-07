# wmx3Api::AdvMotion::PathIntplWithRotationConfiguration

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::PathIntplWithRotationConfiguration
- PathIntplWithRotationConfiguration
- AdvMotion_PathIntplWithRotationConfiguration
- AdvMotion::PathIntplWithRotationConfiguration
- axis
- enableAutoSmooth
- axisCoordinateFlip
- rotationalAxis
- rotationalAxisPolarity
- disableRotationalAxis
- disableXYRotationalMotion
- centerOfRotation
- coordinateType
- enableZAxis
- zAxis
- enableConstProfile
- enableLocalCenterOfRotation
- angleCorrectionMinimumAngle
- angleCorrectionProfile
- numOutputs
- outputType
- outputPoint
- outputTriggerValue
- outputSource
- outputByteAddr
- outputBitAddr
- outputValue

Source pages:
- classwmx3_api_1_1_adv_motion_1_1_path_intpl_with_rotation_configuration.html
- classwmx3_api_1_1_adv_motion_1_1_path_intpl_with_rotation_configuration.html
- classwmx3_api_1_1_adv_motion_1_1_path_intpl_with_rotation_configuration.html

Qualified members:
- wmx3Api::AdvMotion::PathIntplWithRotationConfiguration::enableAutoSmooth :: char enableAutoSmooth
- wmx3Api::AdvMotion::PathIntplWithRotationConfiguration::rotationalAxis :: int rotationalAxis
- wmx3Api::AdvMotion::PathIntplWithRotationConfiguration::rotationalAxisPolarity :: char rotationalAxisPolarity
- wmx3Api::AdvMotion::PathIntplWithRotationConfiguration::disableRotationalAxis :: char disableRotationalAxis
- wmx3Api::AdvMotion::PathIntplWithRotationConfiguration::disableXYRotationalMotion :: char disableXYRotationalMotion
- wmx3Api::AdvMotion::PathIntplWithRotationConfiguration::coordinateType :: PathIntplCoordinateType::T coordinateType
- wmx3Api::AdvMotion::PathIntplWithRotationConfiguration::enableZAxis :: char enableZAxis
- wmx3Api::AdvMotion::PathIntplWithRotationConfiguration::zAxis :: int zAxis
- wmx3Api::AdvMotion::PathIntplWithRotationConfiguration::enableConstProfile :: char enableConstProfile
- wmx3Api::AdvMotion::PathIntplWithRotationConfiguration::enableLocalCenterOfRotation :: char enableLocalCenterOfRotation
- wmx3Api::AdvMotion::PathIntplWithRotationConfiguration::angleCorrectionMinimumAngle :: double angleCorrectionMinimumAngle
- wmx3Api::AdvMotion::PathIntplWithRotationConfiguration::angleCorrectionProfile :: Profile angleCorrectionProfile
- wmx3Api::AdvMotion::PathIntplWithRotationConfiguration::numOutputs :: unsigned int numOutputs

## Overview

This class contains the configuration data for a path interpolation with rotation channel.

## Data members

Part: 1/2

Data member: int axis [ constants::maxPathInterpolateDimensions ]
Description: The X and Y axes commanded by the path interpolation with rotation.

Data member: char enableAutoSmooth
Description: 0: Disable auto smoothing, 1: Enable auto smoothing. If enabled, circular interpolations will automatically be inserted between two consecutive linear interpolations to smooth out the transition and prevent sudden velocity
changes in either axis.

Data member: char axisCoordinateFlip [ constants::maxPathInterpolateDimensions ]
Description: If set to 1 for either or both axes, the coordinates of that axis will be flipped about the starting point of the path interpolation. Thus, target positions in the positive direction will move the axis in the negative direction
instead. The motion of the axes due to the rotational axis will also be reversed.

Data member: int rotationalAxis
Description: The rotational axis commanded by the path interpolation with rotation. This axis must be a single turn axis.

Data member: char rotationalAxisPolarity
Description: The polarity of the rotational axis. 0 or 1 for normal and -1 for reversed polarity.

Data member: char disableRotationalAxis
Description: 0: Rotational axis is enabled. 1: Rotational axis is disabled, and the path interpolation with rotation will operate similarly to a regular path interpolation command. This option may be useful for verifying only the X and Y
axis path without rotating the workpiece.

Data member: char disableXYRotationalMotion
Description: 0: The X and Y axes are rotated around the center of rotation when the rotational axis moves. 1: The X and Y axes are not rotated around the center of rotation when the rotational axis moves. This option may be useful for
verifying the X and Y axis path.

Data member: double centerOfRotation [ constants::maxPathInterpolateDimensions ]
Description: The center of rotation. Whenever the rotational axis moves, the entire path will rotate about this point.

Data member: PathIntplCoordinateType::T coordinateType
Description: The type of coordinates to use when specifying the X and Y axis positions in the path.

Data member: char enableZAxis
Description: 0: Z axis is disabled. 1: Z axis is enabled. The Z axis is an additional axis that may be commanded during the path interpolation with rotation. The Z axis is not affected by the rotational axis, and interpolates between points
linearly. The Z axis does not affect the velocity of the X and Y axes (all velocities are defined as the velocities of just the X and Y axes).

Data member: int zAxis
Description: The Z axis commanded by the path interpolation. This parameter is ignored if the enableZAxis parameter is set to 0.

Data member: char enableConstProfile
Description: 0: A separate profile will be generated for each interpolation segment. 1: Only one profile will be generated for the entire path (only the profile specified for the first segment will be used).

Data member: char enableLocalCenterOfRotation
Description: 0: The rotational axis will face the direction of motion along the path during the execution of each segment. 1: For segments for which useLocalCenterOfRotation is set to 1, the rotational axis will face perpendicular to the
vector from the current X and Y positions along the path to the local center of rotation specified in localCenterOfRotation for that segment.

Data member: double angleCorrectionMinimumAngle
Description: The minimum angle between two segments to pause and apply angle correction, in units of degrees. At the interface between two segments, if the direction along the path changes by this amount or more, the motion along the path
will decelerate to a stop and the rotational axis will rotate by the difference using the angleCorrectionProfile . If this value is set to a value greater than 180 degrees, no angle correction will occur at any segment. If this value is set
to 0, angle correction will occur at the end of every segment.

Data member: Profile angleCorrectionProfile
Description: The profile to use to move the rotational axis during angle correction motion. This profile must be specified even if the angleCorrectionMinimumAngle parameter is greater than 180, because an angle correction operation is
automatically inserted at the beginning of the interpolation if the initial position of the rotary axis does not match the direction of the first interpolation segment in the path.

Data member: unsigned int numOutputs
Description: The number of times to set an output during the path interpolation. The outputs are defined using the first numOutputs indices of the outputType , outputPoint , outputByteAddr , outputBitAddr , outputValue , and
outputTriggerValue arrays.

Data member: PathIntplOutputType::T outputType [ constants::maxPathInterpolateOutputs ]
Description: The trigger condition of each path interpolation output. Trigger conditions are only evaluated after trigger conditions in all earlier indices have triggered.

Data member: unsigned int outputPoint [ constants::maxPathInterpolateOutputs ]
Description: The segment parameter for the RemainingTime , CompletedTime , RemainingDist , CompletedDist , and DistanceRatio trigger conditions.

Part: 2/2

Data member: double outputTriggerValue [ constants::maxPathInterpolateOutputs ]
Description: The time parameter for the RemainingTime and CompletedTime trigger conditions, or the distance parameter for the RemainingDist and CompletedDist trigger conditions, or the ratio parameter for the DistanceRatio trigger
condition.

Data member: PathIntplOutputSource::T outputSource [ constants::maxPathInterpolateOutputs ]
Description: The source of the output to set when the trigger condition is satisfied.

Data member: int outputByteAddr [ constants::maxPathInterpolateOutputs ]
Description: The byte address of the output to set when the trigger condition is satisfied.

Data member: char outputBitAddr [ constants::maxPathInterpolateOutputs ]
Description: The bit of the output to set when the trigger condition is satisfied.

Data member: char outputValue [ constants::maxPathInterpolateOutputs ]
Description: The value to set the output to when the trigger condition is satisfied (0 or 1).
