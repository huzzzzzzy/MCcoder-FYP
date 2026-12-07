# wmx3Api::AdvMotion::PathIntplLookaheadCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::PathIntplLookaheadCommand
- PathIntplLookaheadCommand
- AdvMotion_PathIntplLookaheadCommand
- AdvMotion::PathIntplLookaheadCommand
- numPoints
- point

Source pages:
- classwmx3_api_1_1_adv_motion_1_1_path_intpl_lookahead_command.html
- classwmx3_api_1_1_adv_motion_1_1_path_intpl_lookahead_command.html

Qualified members:
- wmx3Api::AdvMotion::PathIntplLookaheadCommand::numPoints :: unsigned int numPoints

## Overview

This class contains data for path interpolation with look ahead.

## Data members

Data member: unsigned int numPoints
Description: The number of points (segments) to append to the path interpolation with look ahead.

Data member: PathIntplLookaheadCommandPoint point [ constants::maxPathIntplLookaheadAppendPoints ]
Description: An array of PathIntplLookaheadCommandPoint objects that define the parameters for each point. The first numPoints indices must contain the point parameter data.
