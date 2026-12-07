# wmx3Api::AdvMotion::PathIntplLookaheadCommandPoint

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::PathIntplLookaheadCommandPoint
- PathIntplLookaheadCommandPoint
- AdvMotion_PathIntplLookaheadCommandPoint
- AdvMotion::PathIntplLookaheadCommandPoint
- type
- data

Source pages:
- classwmx3_api_1_1_adv_motion_1_1_path_intpl_lookahead_command_point.html
- classwmx3_api_1_1_adv_motion_1_1_path_intpl_lookahead_command_point.html

Qualified members:
- wmx3Api::AdvMotion::PathIntplLookaheadCommandPoint::type :: PathIntplLookaheadSegmentType::T type

## Overview

This class contains data for one point in the path interpolation with look ahead motion command.

Nested types:
- Data

## Data members

Data member: union Data
Description: This union defines the structs containing parameters for each segment type. The parameters should be specified in the struct corresponding to the PathIntplLookaheadSegmentType of this point. More...

Data member: PathIntplLookaheadSegmentType::T type
Description: The segment type of this point. The segment type determines whether this point is a linear or circular interpolation, and if it is a circular interpolation, the parameters that define the arc.

Data member: union wmx3Api::AdvMotion::PathIntplLookaheadCommandPoint::Data data
