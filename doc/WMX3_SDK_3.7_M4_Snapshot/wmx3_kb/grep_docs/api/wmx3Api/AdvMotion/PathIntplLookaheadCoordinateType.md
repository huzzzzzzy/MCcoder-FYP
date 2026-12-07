# wmx3Api::AdvMotion::PathIntplLookaheadCoordinateType

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::PathIntplLookaheadCoordinateType
- PathIntplLookaheadCoordinateType
- AdvMotion_PathIntplLookaheadCoordinateType
- AdvMotion::PathIntplLookaheadCoordinateType
- Absolute
- RelativeFromPreviousPoint
- RelativeFromStart

Source pages:
- classwmx3_api_1_1_adv_motion_1_1_path_intpl_lookahead_coordinate_type.html
- classwmx3_api_1_1_adv_motion_1_1_path_intpl_lookahead_coordinate_type.html

Enum values:
- wmx3Api::AdvMotion::PathIntplLookaheadCoordinateType::Absolute
- wmx3Api::AdvMotion::PathIntplLookaheadCoordinateType::RelativeFromPreviousPoint
- wmx3Api::AdvMotion::PathIntplLookaheadCoordinateType::RelativeFromStart

## Overview

This enumerator class enumerates the coordinate types of path interpolations with look ahead. The coordinate type determines how the coordinates are specified when defining positions in a path interpolation with look ahead.

## Enumerator documentation

Enumerator: wmx3Api::AdvMotion::PathIntplLookaheadCoordinateType::Absolute
Description: The points are specified in absolute coordinates.

Enumerator: wmx3Api::AdvMotion::PathIntplLookaheadCoordinateType::RelativeFromPreviousPoint
Description: The points are specified in coordinates relative from the previous point.

Enumerator: wmx3Api::AdvMotion::PathIntplLookaheadCoordinateType::RelativeFromStart
Description: The points are specified in coordinates relative from the start of the path.
