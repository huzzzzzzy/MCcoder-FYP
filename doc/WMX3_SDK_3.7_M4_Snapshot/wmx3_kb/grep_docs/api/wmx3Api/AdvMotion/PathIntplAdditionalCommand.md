# wmx3Api::AdvMotion::PathIntplAdditionalCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::PathIntplAdditionalCommand
- PathIntplAdditionalCommand
- AdvMotion_PathIntplAdditionalCommand
- AdvMotion::PathIntplAdditionalCommand
- profile
- numPoints
- type
- direction
- target
- centerPos
- timeMilliseconds
- autoSmoothRadius

Source pages:
- classwmx3_api_1_1_adv_motion_1_1_path_intpl_additional_command.html
- classwmx3_api_1_1_adv_motion_1_1_path_intpl_additional_command.html

Qualified members:
- wmx3Api::AdvMotion::PathIntplAdditionalCommand::numPoints :: unsigned int numPoints

## Overview

This class contains data for additional interpolation segment data for path interpolation.

## Data members

Data member: Profile profile [ constants::maxPathInterpolateAppendPoints ]
Description: The profile of the motion command for each segment.

Data member: unsigned int numPoints
Description: The number of segments in the path interpolation. This value must be at least 1 and at most maxPathInterpolateAppendPoints .

Data member: PathIntplSegmentType::T type [ constants::maxPathInterpolateAppendPoints ]
Description: The segment types of the segments in the path interpolation.

Data member: char direction [ constants::maxPathInterpolateAppendPoints ]
Description: For circular interpolation segments, 1 for counterclockwise and -1 for clockwise motion. This value only affects circular interpolation segments. This value should be specified in the indices for which type is Circular .

Data member: double target [ constants::maxPathInterpolateDimensions ][ constants::maxPathInterpolateAppendPoints ]
Description: The target positions for each segment.

Data member: double centerPos [ constants::maxPathInterpolateDimensions ][ constants::maxPathInterpolateAppendPoints ]
Description: The center positions for circular interpolation segments. This value only affects circular interpolation segments. This value should be specified in the indices for which type is Circular .

Data member: double timeMilliseconds [ constants::maxPathInterpolateAppendPoints ]
Description: The pause time for pause segments, in units of milliseconds. This value only affects pause segments. This value should be specified in the indices for which type is Pause .

Data member: double autoSmoothRadius [ constants::maxPathInterpolateAppendPoints ]
Description: The distance along the linear interpolation to replace with a circular interpolation if enableAutoSmooth is set to enabled. If either linear interpolation is shorter than this value, this value will be reduced to equal the
shorter of the two linear interpolations.
