# wmx3Api::AdvMotion::PathIntplLookaheadConfiguration

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::PathIntplLookaheadConfiguration
- PathIntplLookaheadConfiguration
- AdvMotion_PathIntplLookaheadConfiguration
- AdvMotion::PathIntplLookaheadConfiguration
- axisCount
- axis
- velocityLimit
- accLimit
- compositeVel
- compositeAcc
- sampleDistance
- setOverrideTime
- overrideTimePointsPerMillisecond
- setAngleTolerance
- angleToleranceDegrees
- coordinateType
- stopOnEmptyBuffer
- setSmoothingTime
- firstSmoothingTimeMilliseconds
- secondSmoothingTimeMilliseconds

Source pages:
- classwmx3_api_1_1_adv_motion_1_1_path_intpl_lookahead_configuration.html
- classwmx3_api_1_1_adv_motion_1_1_path_intpl_lookahead_configuration.html
- classwmx3_api_1_1_adv_motion_1_1_path_intpl_lookahead_configuration.html

Qualified members:
- wmx3Api::AdvMotion::PathIntplLookaheadConfiguration::axisCount :: unsigned int axisCount
- wmx3Api::AdvMotion::PathIntplLookaheadConfiguration::compositeVel :: double compositeVel
- wmx3Api::AdvMotion::PathIntplLookaheadConfiguration::compositeAcc :: double compositeAcc
- wmx3Api::AdvMotion::PathIntplLookaheadConfiguration::sampleDistance :: double sampleDistance
- wmx3Api::AdvMotion::PathIntplLookaheadConfiguration::setOverrideTime :: bool setOverrideTime
- wmx3Api::AdvMotion::PathIntplLookaheadConfiguration::overrideTimePointsPerMillisecond :: unsigned int overrideTimePointsPerMillisecond
- wmx3Api::AdvMotion::PathIntplLookaheadConfiguration::setAngleTolerance :: bool setAngleTolerance
- wmx3Api::AdvMotion::PathIntplLookaheadConfiguration::angleToleranceDegrees :: double angleToleranceDegrees
- wmx3Api::AdvMotion::PathIntplLookaheadConfiguration::coordinateType :: PathIntplLookaheadCoordinateType::T coordinateType
- wmx3Api::AdvMotion::PathIntplLookaheadConfiguration::stopOnEmptyBuffer :: bool stopOnEmptyBuffer
- wmx3Api::AdvMotion::PathIntplLookaheadConfiguration::setSmoothingTime :: bool setSmoothingTime

## Overview

This class contains the configuration data for a path interpolation with look ahead channel.

## Data members

Part: 1/2

Data member: unsigned int axisCount
Description: The axis count of the path interpolation with look ahead channel. This determines the number of axes that will be defined in the axis array. The maximum number of axes that may be controlled is maxPathIntplLookaheadDimensions .

Data member: int axis [ constants::maxPathIntplLookaheadDimensions ]
Description: An array containing the axes that can be used in the path interpolation with look ahead channel. Only the axes defined here may be commanded in the interpolation segments of the path interpolation. The axisCount member of this
class determines the number of axes defined in this array.

Data member: double velocityLimit [ constants::maxPathIntplLookaheadDimensions ]
Description: An array containing the velocity limits of each axis, in user units per second. The velocity limit will be applied to the axis defined in the same index of the axis array. If set to 0, that axis will have no velocity limit.

Data member: double accLimit [ constants::maxPathIntplLookaheadDimensions ]
Description: An array containing the acceleration limits of each axis, in user units per second squared. The acceleration limit will be applied to the axis defined in the same index of the axis array. If set to 0, that axis will have no
acceleration limit.

Data member: double compositeVel
Description: The composite velocity along the interpolation path, in user units per second. This is the velocity at which the interpolating axes travel along the path. A nonzero value must be specified. The actual velocity at each point
along the path will be reduced based on the velocity and acceleration limits of each axis.

Data member: double compositeAcc
Description: The composite acceleration along the interpolation path, in user units per second squared. This is the acceleration at which the interpolating axes travel along the path. A nonzero value must be specified. The actual
acceleration at each point along the path will be reduced based on the velocity and acceleration limits of each axis.

Data member: double sampleDistance
Description: The distance between the samples taken to calculate the velocity and acceleration limits. Increasing this value will reduce the precision of the generated look ahead profile. This can cause the acceleration or velocity to stray
further from the specified limits, or cause jitter in the acceleration. However, increasing this value will also increase the look ahead distance, meaning that the look ahead algorithm will be able to detect sudden changes in the velocity
or acceleration along the path from farther away. The distance of the path that can be stored in the buffer of a path interpolation with look ahead channel is equal to this value multiplied by maxPathIntplLookaheadAppendPoints . Attempting
to add segments to the path exceeding this distance will cause the ChannelNotEnoughSpace to be returned. As the motion continues along the path, buffer space is freed so more segments can be added to the path.

Data member: bool setOverrideTime
Description: When set to TRUE, the override time can be specified with the overrideTimePointsPerMillisecond parameter. The override time determines the amount of time that points appended to the path will not affect the velocity and
acceleration along the path. This parameter is only applicable when adding points to the path while the path is executing motion. When this parameter is set to FALSE, the default override time of 1ms per 2000 points remaining in the path
(minimum 8ms) is used. Most users should keep this parameter at FALSE.

Data member: unsigned int overrideTimePointsPerMillisecond
Description: If the setOverrideTime parameter is set to TRUE, this parameter determines the override time when points are appended to the path while in motion. This parameter is specified in units of points per millisecond. A larger value
will allocate a shorter override time (as 1ms is allocated for a larger number of points) and a smaller value will allocate a longer override time. A shorter override time may be suitable for fast CPUs and a longer override time may be
suitable for slow CPUs. As an example, if this parameter is set to 1000, there are 30000 points remaining in the path, and 20000 more points are added, the allocated override time is (30000 + 20000) / 1000 = 50ms. This parameter can be
useful if the command position suddenly changes along the path when using a very slow CPU, or to potentially slightly reduce the time taken to traverse the path when using a very fast CPU. This parameter has no effect when points are
appended to the path while not in motion. The lastOverridePointsPerMillisecond status can be read after appending points to the path while in motion to see how many points were actually processed per millisecond. The
lastOverridePointsPerMillisecond status will contain 0 if the lastOverrideTimeMilliseconds status is also 0. If this occurs, points should be appended while a larger number of points remain in the path, or a larger number of points should
be appended at once.

Data member: bool setAngleTolerance
Description: When set to TRUE, the angle tolerance between interpolation segments is set to the value of angleToleranceDegrees . When set to FALSE, the angle tolerance between interpolation segments is set to the default value of 1 degree.
See the description of angleToleranceDegrees for additional information.

Part: 2/2

Data member: double angleToleranceDegrees
Description: This value is ignored if setAngleTolerance is set to FALSE. This value sets the tolerance for the change in direction at the interface between two interpolation segments. If this tolerance is exceeded, the interpolating axes
will stop at the interface. If the change in direction is less than this value, the interpolation axes will turn the corner without coming to a stop. Two linear interpolations that move in the same direction have a 0 degree change in
direction. Two linear interpolations that move in opposite directions will have a 180 degree change in direction. The change in direction is always between 0 and 180 degrees. This parameter is specified in units of degrees.

Data member: PathIntplLookaheadCoordinateType::T coordinateType
Description: The type of coordinates to use when specifying the axis positions in the path.

Data member: bool stopOnEmptyBuffer
Description: If set to TRUE, the state of the path interpolation with look ahead channel will automatically change to Stopped when the last command in the buffer is executed and the buffer becomes empty.

Data member: bool setSmoothingTime
Description: If set to TRUE, a moving average filter will be applied to the individual axes of the path interpolation with look ahead command. This will alter the shape of the path. If set to FALSE, the path interpolation with look ahead
motion profile will be generated normally.

Data member: double firstSmoothingTimeMilliseconds [ constants::maxPathIntplLookaheadDimensions ]
Description: If the setSmoothingTime is set to TRUE, this parameter specifies the first smoothing time to apply to the individual axes of the path interpolation with look ahead in units of milliseconds. This is the smoothing time applied
during the first pass of the two-pass filter. When this value is converted from milliseconds to cycles, it must be less than maxPathIntplLookaheadSmoothingCycles cycles.

Data member: double secondSmoothingTimeMilliseconds [ constants::maxPathIntplLookaheadDimensions ]
Description: If the setSmoothingTime is set to TRUE, this parameter specifies the second smoothing time to apply to the individual axes of the path interpolation with look ahead in units of milliseconds. This is the smoothing time applied
during the second pass of the two-pass filter. When this value is converted from milliseconds to cycles, it must be less than maxPathIntplLookaheadSmoothingCycles cycles.
