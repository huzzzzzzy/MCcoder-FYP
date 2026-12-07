# wmx3Api::AdvMotion::TotalTimeSplineCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::TotalTimeSplineCommand
- TotalTimeSplineCommand
- AdvMotion_TotalTimeSplineCommand
- AdvMotion::TotalTimeSplineCommand
- dimensionCount
- axis
- totalTimeMilliseconds
- ignoreDimensionForDistanceCalc

Source pages:
- classwmx3_api_1_1_adv_motion_1_1_total_time_spline_command.html
- classwmx3_api_1_1_adv_motion_1_1_total_time_spline_command.html

Qualified members:
- wmx3Api::AdvMotion::TotalTimeSplineCommand::dimensionCount :: unsigned int dimensionCount
- wmx3Api::AdvMotion::TotalTimeSplineCommand::totalTimeMilliseconds :: double totalTimeMilliseconds

## Overview

This class contains data for a spline command in which the total time is specified.

## Data members

Data member: unsigned int dimensionCount
Description: The number of axes in the spline. This value must be between 1 and maxSplineDimensions .

Data member: int axis [ constants::maxSplineDimensions ]
Description: The axes of the spline motion command. The axes are specified in the first dimensionCount indices.

Data member: double totalTimeMilliseconds
Description: The total time to complete the spline in, in units of milliseconds.

Data member: unsigned char ignoreDimensionForDistanceCalc [ constants::maxSplineDimensions ]
Description: This value can be set to 1 to ignore particular axes when calculating the distances between points. The distance between points is used to calculate the time at which that point is traversed, with longer distances receiving a
proportionally longer amount of time to traverse. This parameter allows axes which should not be considered for this distance calculation (for example, rotary axes) to be ignored.
