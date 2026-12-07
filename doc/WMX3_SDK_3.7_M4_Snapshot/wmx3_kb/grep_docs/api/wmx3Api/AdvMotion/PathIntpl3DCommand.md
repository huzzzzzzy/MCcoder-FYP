# wmx3Api::AdvMotion::PathIntpl3DCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::PathIntpl3DCommand
- PathIntpl3DCommand
- AdvMotion_PathIntpl3DCommand
- AdvMotion::PathIntpl3DCommand
- axis
- profile
- numPoints
- type
- target
- circleIntermediateTarget
- timeMilliseconds
- enableAutoSmooth
- autoSmoothRadius
- enableConstProfile
- numOutputs
- outputType
- outputPoint
- outputTriggerValue
- outputSource
- outputByteAddr
- outputBitAddr
- outputValue

Source pages:
- classwmx3_api_1_1_adv_motion_1_1_path_intpl3_d_command.html
- classwmx3_api_1_1_adv_motion_1_1_path_intpl3_d_command.html

Qualified members:
- wmx3Api::AdvMotion::PathIntpl3DCommand::numPoints :: unsigned int numPoints
- wmx3Api::AdvMotion::PathIntpl3DCommand::enableAutoSmooth :: char enableAutoSmooth
- wmx3Api::AdvMotion::PathIntpl3DCommand::enableConstProfile :: char enableConstProfile
- wmx3Api::AdvMotion::PathIntpl3DCommand::numOutputs :: unsigned int numOutputs

## Overview

This class contains data for a 3D path interpolation motion command.

## Data members

Data member: int axis [ constants::max3DPathInterpolateDimensions ]
Description: The axes of the motion command.

Data member: Profile profile [ constants::maxPathInterpolateAppendPoints ]
Description: The profile of the motion command for each segment.

Data member: unsigned int numPoints
Description: The number of segments in the path interpolation. This value must be at least 1 and at most maxPathInterpolateAppendPoints .

Data member: PathIntplSegmentType::T type [ constants::maxPathInterpolateAppendPoints ]
Description: The segment types of the segments in the path interpolation.

Data member: double target [ constants::max3DPathInterpolateDimensions ][ constants::maxPathInterpolateAppendPoints ]
Description: The target positions for each segment.

Data member: double circleIntermediateTarget [ constants::max3DPathInterpolateDimensions ][ constants::maxPathInterpolateAppendPoints ]
Description: For circular interpolation segments, the intermediate position that the arc travels through. This value only affects circular interpolation segments. This value should be specified in the indices for which type is Circular .

Data member: double timeMilliseconds [ constants::maxPathInterpolateAppendPoints ]
Description: The pause time for pause segments, in units of milliseconds. This value only affects pause segments. This value should be specified in the indices for which type is Pause .

Data member: char enableAutoSmooth
Description: 0: Disable auto smoothing, 1: Enable auto smoothing. If enabled, circular interpolations will automatically be inserted between two consecutive linear interpolations to smooth out the transition and prevent the interpolating
axes from changing the velocity suddenly.

Data member: double autoSmoothRadius [ constants::maxPathInterpolateAppendPoints ]
Description: The distance along the linear interpolation to replace with a circular interpolation if enableAutoSmooth is set to enabled. If either linear interpolation is shorter than this value, this value will be reduced to equal the
shorter of the two linear interpolations.

Data member: char enableConstProfile
Description: If set to 0, a separate profile will be calculated for each interpolation segment. If set to 1, only one profile will be calculated for the entire path (only the first index of the profile array will be used).

Data member: unsigned int numOutputs
Description: The number of times to set an output during the path interpolation. The outputs should be defined using the first numOutputs indices of the outputType, outputPoint, outputByteAddr, outputBitAddr, outputValue, and
outputTriggerValue arrays.

Data member: PathIntplOutputType::T outputType [ constants::maxPathInterpolateOutputs ]
Description: The trigger condition of each path interpolation output. Trigger conditions are only evaluated after trigger conditions in all earlier indices have triggered.

Data member: unsigned int outputPoint [ constants::maxPathInterpolateOutputs ]
Description: The segment parameter for the RemainingTime , CompletedTime , RemainingDist , CompletedDist , and DistanceRatio trigger conditions.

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

## SDK 3.7 项目用法

- [path](../../../guide/sdk37-compat/path.md)
