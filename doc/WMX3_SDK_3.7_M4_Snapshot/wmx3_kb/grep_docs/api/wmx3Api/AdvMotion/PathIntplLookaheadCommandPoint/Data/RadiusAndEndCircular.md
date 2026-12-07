# wmx3Api::AdvMotion::PathIntplLookaheadCommandPoint::Data::RadiusAndEndCircular

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvMotion::PathIntplLookaheadCommandPoint::Data
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::PathIntplLookaheadCommandPoint::Data::RadiusAndEndCircular
- RadiusAndEndCircular
- AdvMotion_PathIntplLookaheadCommandPoint_Data_radiusAndEndCircular
- AdvMotion::PathIntplLookaheadCommandPoint::Data::RadiusAndEndCircular
- axis
- endPos
- radius
- clockwise
- setSegmentCompositeVel
- segmentCompositeVel
- auxiliaryAxisCount
- auxiliaryAxis
- auxiliaryTarget

Source pages:
- structwmx3_api_1_1_adv_motion_1_1_path_intpl_lookahead_command_point_1_1_data_1_1_radius_and_end_circular.html
- structwmx3_api_1_1_adv_motion_1_1_path_intpl_lookahead_command_point_1_1_data_1_1_radius_and_end_circular.html

Qualified members:
- wmx3Api::AdvMotion::PathIntplLookaheadCommandPoint::Data::RadiusAndEndCircular::radius :: double radius
- wmx3Api::AdvMotion::PathIntplLookaheadCommandPoint::Data::RadiusAndEndCircular::clockwise :: unsigned char clockwise
- wmx3Api::AdvMotion::PathIntplLookaheadCommandPoint::Data::RadiusAndEndCircular::setSegmentCompositeVel :: bool setSegmentCompositeVel
- wmx3Api::AdvMotion::PathIntplLookaheadCommandPoint::Data::RadiusAndEndCircular::segmentCompositeVel :: double segmentCompositeVel
- wmx3Api::AdvMotion::PathIntplLookaheadCommandPoint::Data::RadiusAndEndCircular::auxiliaryAxisCount :: unsigned int auxiliaryAxisCount

## Overview

This structure contains the arguments for the RadiusAndEndCircular segment type.

## Data members

Data member: int axis [2]
Description: The two axes commanded by this circular segment. The axes commanded in this circular segment must be a subset of the axes configured to be commanded by this path interpolation channel (see PathIntplLookaheadConfiguration ).

Data member: double endPos [2]
Description: The end position of the circular segment, specified as the absolute positions of the two interpolating axes. The end position must be at least 1e-6 user units away from the start position.

Data member: double radius
Description: The arc radius of the circular segment. A positive radius generates an arc of equal to or less than 180 degrees. A negative radius generates an arc of equal to or greater than 180 degrees. A radius with an absolute value
smaller than half the distance to the end point generates an arc of 180 degrees.

Data member: unsigned char clockwise
Description: If set to 0, the motion will be in the counterclockwise direction. If set to 1, the motion will be in the clockwise direction.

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
