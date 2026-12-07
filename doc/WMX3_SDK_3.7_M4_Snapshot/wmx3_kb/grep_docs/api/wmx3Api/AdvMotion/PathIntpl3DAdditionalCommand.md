# wmx3Api::AdvMotion::PathIntpl3DAdditionalCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::PathIntpl3DAdditionalCommand
- PathIntpl3DAdditionalCommand
- AdvMotion_PathIntpl3DAdditionalCommand
- AdvMotion::PathIntpl3DAdditionalCommand
- profile
- numPoints
- type
- target
- circleIntermediateTarget
- timeMilliseconds
- autoSmoothRadius

Source pages:
- classwmx3_api_1_1_adv_motion_1_1_path_intpl3_d_additional_command.html
- classwmx3_api_1_1_adv_motion_1_1_path_intpl3_d_additional_command.html

Qualified members:
- wmx3Api::AdvMotion::PathIntpl3DAdditionalCommand::numPoints :: unsigned int numPoints

## Overview

This class contains data for additional interpolation segment data for 3D path interpolation.

## Data members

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

Data member: double autoSmoothRadius [ constants::maxPathInterpolateAppendPoints ]
Description: The distance along the linear interpolation to replace with a circular interpolation if enableAutoSmooth is set to enabled. If either linear interpolation is shorter than this value, this value will be reduced to equal the
shorter of the two linear interpolations.
