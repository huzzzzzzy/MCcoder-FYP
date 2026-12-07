# wmx3Api::AdvMotion::VelAccLimitedSplineCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::VelAccLimitedSplineCommand
- VelAccLimitedSplineCommand
- AdvMotion_VelAccLimitedSplineCommand
- AdvMotion::VelAccLimitedSplineCommand
- dimensionCount
- axis
- velLimit
- accLimit
- compositeVel
- compositeAcc
- ignoreDimensionForDistanceCalc
- sampleMultiplier
- sampleMultiplierCubicDistribution

Source pages:
- classwmx3_api_1_1_adv_motion_1_1_vel_acc_limited_spline_command.html
- classwmx3_api_1_1_adv_motion_1_1_vel_acc_limited_spline_command.html

Qualified members:
- wmx3Api::AdvMotion::VelAccLimitedSplineCommand::dimensionCount :: unsigned int dimensionCount
- wmx3Api::AdvMotion::VelAccLimitedSplineCommand::compositeVel :: double compositeVel
- wmx3Api::AdvMotion::VelAccLimitedSplineCommand::compositeAcc :: double compositeAcc
- wmx3Api::AdvMotion::VelAccLimitedSplineCommand::sampleMultiplier :: unsigned int sampleMultiplier
- wmx3Api::AdvMotion::VelAccLimitedSplineCommand::sampleMultiplierCubicDistribution :: unsigned char sampleMultiplierCubicDistribution

## Overview

This class contains data for a spline command in which the spline is traversed while staying within the specified velocity and acceleration limits for each axis.

## Data members

Data member: unsigned int dimensionCount
Description: The number of axes in the spline. This value must be between 1 and maxSplineDimensions .

Data member: int axis [ constants::maxSplineDimensions ]
Description: The axes of the spline motion command. The axes are specified in the first dimensionCount indices.

Data member: double velLimit [ constants::maxSplineDimensions ]
Description: The velocity limit for the axis specified in the same index. The units are in user units per second. If 0 is specified, that axis is considered to have no velocity limit.

Data member: double accLimit [ constants::maxSplineDimensions ]
Description: The acceleration limit for the axis specified in the same index. The units are in user units per second^2. If 0 is specified, that axis is considered to have no acceleration limit.

Data member: double compositeVel
Description: The velocity to travel along the spline, in user units per second. This velocity will be used to traverse the spline while none of the axes reach the axis velocity and acceleration limits.

Data member: double compositeAcc
Description: The acceleration to travel along the spline, in user units per second^2. This acceleration will be used to traverse the spline while none of the axes reach the axis velocity and acceleration limits.

Data member: unsigned char ignoreDimensionForDistanceCalc [ constants::maxSplineDimensions ]
Description: This value can be set to 1 to ignore particular axes when calculating the distances between points. The distance between points is used to calculate the time at which that point is traversed, with longer distances receiving a
proportionally longer amount of time to traverse. This parameter allows axes which should not be considered for this distance calculation (for example, rotary axes) to be ignored.

Data member: unsigned int sampleMultiplier
Description: If set to 2 or higher, it will increase the number of point samples by that factor. For example, if the number of points is 100 and sampleMultiplier is 5, a total of 500 samples will be taken. This has the effect of reducing
fluctuations of the velocity along the spline.

Data member: unsigned char sampleMultiplierCubicDistribution
Description: If set to 1, the additional samples taken by the SampleMultiplier parameter will follow a cubic distribution, so that more samples are taken near the original points. This option can reduce fluctuations in the velocity while
keeping the same number of samples.
