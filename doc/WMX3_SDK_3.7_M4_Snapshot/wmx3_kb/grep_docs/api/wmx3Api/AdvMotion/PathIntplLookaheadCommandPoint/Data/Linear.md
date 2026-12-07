# wmx3Api::AdvMotion::PathIntplLookaheadCommandPoint::Data::Linear

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvMotion::PathIntplLookaheadCommandPoint::Data
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::PathIntplLookaheadCommandPoint::Data::Linear
- Linear
- AdvMotion_PathIntplLookaheadCommandPoint_Data_linear
- AdvMotion::PathIntplLookaheadCommandPoint::Data::Linear
- axisCount
- axis
- target
- smoothRadius
- setSegmentCompositeVel
- segmentCompositeVel
- auxiliaryAxisCount
- auxiliaryAxis
- auxiliaryTarget

Source pages:
- structwmx3_api_1_1_adv_motion_1_1_path_intpl_lookahead_command_point_1_1_data_1_1_linear.html
- structwmx3_api_1_1_adv_motion_1_1_path_intpl_lookahead_command_point_1_1_data_1_1_linear.html

Qualified members:
- wmx3Api::AdvMotion::PathIntplLookaheadCommandPoint::Data::Linear::axisCount :: unsigned int axisCount
- wmx3Api::AdvMotion::PathIntplLookaheadCommandPoint::Data::Linear::smoothRadius :: double smoothRadius
- wmx3Api::AdvMotion::PathIntplLookaheadCommandPoint::Data::Linear::setSegmentCompositeVel :: bool setSegmentCompositeVel
- wmx3Api::AdvMotion::PathIntplLookaheadCommandPoint::Data::Linear::segmentCompositeVel :: double segmentCompositeVel
- wmx3Api::AdvMotion::PathIntplLookaheadCommandPoint::Data::Linear::auxiliaryAxisCount :: unsigned int auxiliaryAxisCount

## Overview

This structure contains the arguments for the Linear segment type.

## Data members

Data member: unsigned int axisCount
Description: The number of axes in the linear segment. This determines the number of axes that will be defined in the axis array.

Data member: int axis [ constants::maxPathIntplLookaheadDimensions ]
Description: An array containing the axes that are commanded in this linear segment. The axisCount member of this struct determines the number of axes defined in this array. The axes commanded in this linear segment must be a subset of the
axes configured to be commanded by this path interpolation channel (see PathIntplLookaheadConfiguration ).

Data member: double target [ constants::maxPathIntplLookaheadDimensions ]
Description: An array containing the absolute target positions for the axes commanded by this linear segment. The target position will be set for the axis defined in the same index of the axis array.

Data member: double smoothRadius
Description: The distance along this linear segment and the distance along the next linear segment to replace with a circular segment. This value has no effect if the type of this segment is circular, if the type of the next segment is
circular, or if this segment and the next segment do not exist in the same 3D space. Two linear segments are considered to exist in the same 3D space if the number of axes shared between them is 3 or less. Increasing the smoothing radius
will allow the linear segments to be traversed at a higher velocity, but because of the larger radius of smoothing, the path will stray a greater amount from the original commanded path. Whenever there is a sequence of three or more linear
segments, the radius of smoothing will automatically be adjusted to prevent one smoothing segment from causing the next smoothing segment to have a tiny radius.

Data member: bool setSegmentCompositeVel
Description: When set to TRUE, this point will override the compositeVel configured for the entire path with segmentCompositeVel while executing this segment. This allows the composite velocity along the path to be adjusted for specific
parts of the path.

Data member: double segmentCompositeVel
Description: This value is ignored if setSegmentCompositeVel is set to FALSE. This value overrides the compositeVel configured for the entire path during the execution of the segment defined in this class. This value has no effect if set to
0. This value has no effect if the type is not Linear or one of the circular segment types.

Data member: unsigned int auxiliaryAxisCount
Description: The number of auxiliary axes commanded by this segment. Auxiliary axes interpolate with the circular interpolation to move to the specified target position.

Data member: int auxiliaryAxis [ constants::maxPathIntplLookaheadAuxiliaryAxes ]
Description: An array containing the auxiliary axes that are commanded by this segment. The auxiliaryAxisCount member of this struct determines the number of axes defined in this array. The axes commanded in this segment must be a subset of
the axes configured to be commanded by this path interpolation channel (see PathIntplLookaheadConfiguration ).

Data member: double auxiliaryTarget [ constants::maxPathIntplLookaheadAuxiliaryAxes ]
Description: An array containing the target positions of the auxiliary axes.
