# wmx3Api::AdvMotion::PathIntplLookaheadSegmentType

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::PathIntplLookaheadSegmentType
- PathIntplLookaheadSegmentType
- AdvMotion_PathIntplLookaheadSegmentType
- AdvMotion::PathIntplLookaheadSegmentType
- Linear
- CenterAndLengthCircular
- CenterAndEndCircular
- ThroughAndEndCircular
- LengthAndEndCircular
- RadiusAndEndCircular
- ThroughAndEnd3DCircular
- Sleep
- SetOutputBit

Source pages:
- classwmx3_api_1_1_adv_motion_1_1_path_intpl_lookahead_segment_type.html
- classwmx3_api_1_1_adv_motion_1_1_path_intpl_lookahead_segment_type.html

Enum values:
- wmx3Api::AdvMotion::PathIntplLookaheadSegmentType::Linear
- wmx3Api::AdvMotion::PathIntplLookaheadSegmentType::CenterAndLengthCircular
- wmx3Api::AdvMotion::PathIntplLookaheadSegmentType::CenterAndEndCircular
- wmx3Api::AdvMotion::PathIntplLookaheadSegmentType::ThroughAndEndCircular
- wmx3Api::AdvMotion::PathIntplLookaheadSegmentType::LengthAndEndCircular
- wmx3Api::AdvMotion::PathIntplLookaheadSegmentType::RadiusAndEndCircular
- wmx3Api::AdvMotion::PathIntplLookaheadSegmentType::ThroughAndEnd3DCircular
- wmx3Api::AdvMotion::PathIntplLookaheadSegmentType::Sleep
- wmx3Api::AdvMotion::PathIntplLookaheadSegmentType::SetOutputBit

## Overview

This enumerator class enumerates the segment types of motion segments in a path interpolation with look ahead.

## Enumerator documentation

Enumerator: wmx3Api::AdvMotion::PathIntplLookaheadSegmentType::Linear
Description: The segment is a linear interpolation segment.

Enumerator: wmx3Api::AdvMotion::PathIntplLookaheadSegmentType::CenterAndLengthCircular
Description: The segment is a circular interpolation segment defined by the center point and arc length.

Enumerator: wmx3Api::AdvMotion::PathIntplLookaheadSegmentType::CenterAndEndCircular
Description: The segment is a circular interpolation segment defined by the center point and end point.

Enumerator: wmx3Api::AdvMotion::PathIntplLookaheadSegmentType::ThroughAndEndCircular
Description: The segment is a circular interpolation segment defined by an intermediate through point and end point.

Enumerator: wmx3Api::AdvMotion::PathIntplLookaheadSegmentType::LengthAndEndCircular
Description: The segment is a circular interpolation segment defined by the end point and arc length.

Enumerator: wmx3Api::AdvMotion::PathIntplLookaheadSegmentType::RadiusAndEndCircular
Description: The segment is a circular interpolation segment defined by the end point and arc radius.

Enumerator: wmx3Api::AdvMotion::PathIntplLookaheadSegmentType::ThroughAndEnd3DCircular
Description: The segment is a three-dimensional circular interpolation segment defined by an intermediate through point and end point.

Enumerator: wmx3Api::AdvMotion::PathIntplLookaheadSegmentType::Sleep
Description: The motion is paused for a specified period when this command is executed. The axes will decelerate to zero velocity wherever this command is in the path.

Enumerator: wmx3Api::AdvMotion::PathIntplLookaheadSegmentType::SetOutputBit
Description: An I/O output bit is set when this command is executed.
