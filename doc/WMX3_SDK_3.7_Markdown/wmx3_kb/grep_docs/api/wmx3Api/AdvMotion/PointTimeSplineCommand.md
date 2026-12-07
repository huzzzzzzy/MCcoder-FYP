# wmx3Api::AdvMotion::PointTimeSplineCommand

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: type
Owner: wmx3Api::AdvMotion

Aliases:
- wmx3Api::AdvMotion::PointTimeSplineCommand
- PointTimeSplineCommand
- AdvMotion_PointTimeSplineCommand
- AdvMotion::PointTimeSplineCommand
- dimensionCount
- axis

Source pages:
- classwmx3_api_1_1_adv_motion_1_1_point_time_spline_command.html
- classwmx3_api_1_1_adv_motion_1_1_point_time_spline_command.html

Qualified members:
- wmx3Api::AdvMotion::PointTimeSplineCommand::dimensionCount :: unsigned int dimensionCount

## Overview

This class contains data for a spline command in which the time at each point is specified.

## Data members

Data member: unsigned int dimensionCount
Description: The number of axes in the spline. This value must be between 1 and maxSplineDimensions .

Data member: int axis [ constants::maxSplineDimensions ]
Description: The axes of the spline motion command. The axes are specified in the first dimensionCount indices.
