# wmx3Api::AdvMotion::StartCSplinePos

Kind: method family
Owner: wmx3Api::AdvMotion
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::AdvMotion::StartCSplinePos
- StartCSplinePos
- wmx3Api::AdvMotion

## Signatures

```cpp
WMX3APIFUNC StartCSplinePos(int channel, PointTimeSplineCommand *pSplineCommand, unsigned int numPoints, SplinePoint *pPoint, double *pPointTimeMilliseconds, TriggerEvents *pTriggerEvents = NULL);
```

```cpp
WMX3APIFUNC StartCSplinePos(int channel, TotalTimeSplineCommand *pSplineCommand, unsigned int numPoints, SplinePoint *pPoint, TriggerEvents *pTriggerEvents = NULL);
```

```cpp
WMX3APIFUNC StartCSplinePos(int channel, ProfileSplineCommand *pSplineCommand, unsigned int numPoints, SplinePoint *pPoint, TriggerEvents *pTriggerEvents = NULL);
```

```cpp
WMX3APIFUNC StartCSplinePos(int channel, VelAccLimitedSplineCommand *pSplineCommand, unsigned int numPoints, SplinePoint *pPoint, TriggerEvents *pTriggerEvents = NULL);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `AdvancedMotionApi.h` 第 875 行，探针 `p0064`。
- `AdvancedMotionApi.h` 第 876 行，探针 `p0065`。
- `AdvancedMotionApi.h` 第 877 行，探针 `p0066`。
- `AdvancedMotionApi.h` 第 878 行，探针 `p0067`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明 1



Source: classwmx3_api_1_1_adv_motion.html#ad5629bd13d86e1401c6a469c2916fed7

Start a cubic spline motion command in which the time at each point is specified. The point positions are specified as absolute positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a PointTimeSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pPointTimeMilliseconds An array of doubles that
contain the spline time data. The N-th index of the array specifies the time data of the N-th index of the pPoint array. The length of the array must be equal to numPoints. The times are specified in units of milliseconds.

Remarks

During a cubic spline motion, the commanded axes will traverse each point in order at the specified times. The velocities and accelerations of the commanded axes will be continuous throughout the entire motion, so the resulting path will be
smooth. However, if the points and times are not specified carefully, the commanded axes may reach a very high velocity or acceleration during the motion (although the velocity and acceleration will still be continuous).

This type of spline is suitable if the time at which each point is traversed must be specified.

The first point will automatically be set to the current position of the commanded axes, and does not need to be passed to this function. If the first point passed to this function is equal to the current position of the commanded axes,
that point will be ignored.

The time at each point must be specified in ascending order, or else an error will be returned. The first time will automatically be set to 0, and does not need to be passed to this function. If the first time passed to this function is
equal to 0, that time will be ignored.

When stopping the spline motion using the Stop function, the interpolating axes will decelerate to a stop along the spline path using the approximate maximum composite acceleration that would be applied to the axes when executing the spline
command.

The minimum time between points is 1 microsecond (1e-3 milliseconds). Exceeding this limit will cause the TimeBetweenPointsTooClose error to be returned.

The minimum distance between points is 1e-6 user units. If there are consecutive points with less than this distance, the latter point will be ignored. If this causes the number of points to be less than 2 (excluding the first point), the
PointCountBelowMinimum error will be returned.

See also Spline


## 继承说明 3



Source: classwmx3_api_1_1_adv_motion.html#a110e71966386fa9582a29a47d0b4c0f4

Start a triggered cubic spline motion command with multiple trigger events in which the time at each point is specified. The point positions are specified as absolute positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a PointTimeSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pPointTimeMilliseconds An array of doubles that
contain the spline time data. The N-th index of the array specifies the time data of the N-th index of the pPoint array. The length of the array must be equal to numPoints. The times are specified in units of milliseconds. [in]
pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events.

Remarks

During a cubic spline motion, the commanded axes will traverse each point in order at the specified times. The velocities and accelerations of the commanded axes will be continuous throughout the entire motion, so the resulting path will be
smooth. However, if the points and times are not specified carefully, the commanded axes may reach a very high velocity or acceleration during the motion (although the velocity and acceleration will still be continuous).

This type of spline is suitable if the time at which each point is traversed must be specified.

The first point will automatically be set to the current position of the commanded axes, and does not need to be passed to this function. If the first point passed to this function is equal to the current position of the commanded axes,
that point will be ignored.

The time at each point must be specified in ascending order, or else an error will be returned. The first time will automatically be set to 0, and does not need to be passed to this function. If the first time passed to this function is
equal to 0, that time will be ignored.

When stopping the spline motion using the Stop function, the interpolating axes will decelerate to a stop along the spline path using the approximate maximum composite acceleration that would be applied to the axes when executing the spline
command.

The minimum time between points is 1 microsecond (1e-3 milliseconds). Exceeding this limit will cause the TimeBetweenPointsTooClose error to be returned.

The minimum distance between points is 1e-6 user units. If there are consecutive points with less than this distance, the latter point will be ignored. If this causes the number of points to be less than 2 (excluding the first point), the
PointCountBelowMinimum error will be returned.

The motion will begin when the specified multi-event trigger condition is satisfied.

See also Spline , Trigger Events


## 继承说明 4



Source: classwmx3_api_1_1_adv_motion.html#a89d35c6a740b8ec61b5bc2e0e64ea52a

Start a cubic spline motion command in which the spline is traversed using a motion profile. The point positions are specified as absolute positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a ProfileSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints.

Remarks

During a cubic spline motion, the commanded axes will traverse each point, traveling along the spline using the specified motion profile. The velocities and accelerations of the commanded axes will be continuous throughout the entire
motion, so the resulting path will be smooth. The velocity along the spline will be relatively constant, so one or more commanded axes may have high acceleration if there is a sharp corner in the given point data.

Compared to StartCSplinePos , this function has the following differences:

The velocity, acceleration, jerk, etc. that is used is directly specified instead of being calculated from the specified time.

All available profile shapes in ProfileType can be used.

Acceleration and deceleration along the spline path can stretch over several points or a fraction of a point. With StartCSplinePos , acceleration along the spline path occurs only between the first point and second point, and deceleration
along the spline path occurs only between the last point and second to last point.

This type of spline is suitable for motion where the velocity, acceleration, and profile shape along the spline path needs to be specified, and there is no sharp corner in the given point data. If there is a sharp corner in the point data,
one or more commanded axes may undergo high acceleration, even if the velocity along the spline is relatively constant. At these sharp corners, the velocity may also suddenly and momentarily increase or decrease.

The first point will automatically be set to the current position of the commanded axes, and does not need to be passed to this function. If the first point passed to this function is equal to the current position of the commanded axes,
that point will be ignored.

When stopping the spline motion using the Stop function, the interpolating axes will gradually stop along the spline path using the deceleration parameters specified in the profile argument.

The minimum time between points is 1 microsecond (1e-3 milliseconds). Exceeding this limit will cause the TimeBetweenPointsTooClose error to be returned.

The minimum distance between points is 1e-6 user units. If there are consecutive points with less than this distance, the latter point will be ignored. If this causes the number of points to be less than 2 (excluding the first point), the
PointCountBelowMinimum error will be returned.

If a large value is specified for the sampleMultiplier parameter, the time and distance between points will become smaller from the added sample points, and may cause the TimeBetweenPointsTooClose or DistanceBetweenPointsTooClose errors to
be returned. If this occurs, reduce the sampleMultiplier .

See also Spline


## 继承说明 6



Source: classwmx3_api_1_1_adv_motion.html#aeaa471b5e5f7b195d54a7a596c45ff91

Start a triggered cubic spline motion command with multiple trigger events in which the spline is traversed using a motion profile. The point positions are specified as absolute positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a ProfileSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pTriggerEvents A pointer to an object of the
TriggerEvents class that contains the trigger events.

Remarks

During a cubic spline motion, the commanded axes will traverse each point, traveling along the spline using the specified motion profile. The velocities and accelerations of the commanded axes will be continuous throughout the entire
motion, so the resulting path will be smooth. The velocity along the spline will be relatively constant, so one or more commanded axes may have high acceleration if there is a sharp corner in the given point data.

Compared to StartCSplinePos , this function has the following differences:

The velocity, acceleration, jerk, etc. that is used is directly specified instead of being calculated from the specified time.

All available profile shapes in ProfileType can be used.

Acceleration and deceleration along the spline path can stretch over several points or a fraction of a point. With StartCSplinePos , acceleration along the spline path occurs only between the first point and second point, and deceleration
along the spline path occurs only between the last point and second to last point.

This type of spline is suitable for motion where the velocity, acceleration, and profile shape along the spline path needs to be specified, and there is no sharp corner in the given point data. If there is a sharp corner in the point data,
one or more commanded axes may undergo high acceleration, even if the velocity along the spline is relatively constant. At these sharp corners, the velocity may also suddenly and momentarily increase or decrease.

The first point will automatically be set to the current position of the commanded axes, and does not need to be passed to this function. If the first point passed to this function is equal to the current position of the commanded axes,
that point will be ignored.

When stopping the spline motion using the Stop function, the interpolating axes will gradually stop along the spline path using the deceleration parameters specified in the profile argument.

The minimum time between points is 1 microsecond (1e-3 milliseconds). Exceeding this limit will cause the TimeBetweenPointsTooClose error to be returned.

The minimum distance between points is 1e-6 user units. If there are consecutive points with less than this distance, the latter point will be ignored. If this causes the number of points to be less than 2 (excluding the first point), the
PointCountBelowMinimum error will be returned.

If a large value is specified for the sampleMultiplier parameter, the time and distance between points will become smaller from the added sample points, and may cause the TimeBetweenPointsTooClose or DistanceBetweenPointsTooClose errors to
be returned. If this occurs, reduce the sampleMultiplier .

The motion will begin when the specified multi-event trigger condition is satisfied.

See also Spline , Trigger Events


## 继承说明 7



Source: classwmx3_api_1_1_adv_motion.html#ad3206e873b6c2939565053ef07a13cc6

Start a cubic spline motion command in which the total time to complete the spline is specified. The point positions are specified as absolute positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a TotalTimeSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints.

Remarks

During a cubic spline motion, the commanded axes will traverse each point, completing the spline using the specified total time. The velocities and accelerations of the commanded axes will be continuous throughout the entire motion, so the
resulting path will be smooth. The velocity along the spline will be relatively constant, so one or more commanded axes may undergo high acceleration if there is a sharp corner in the given point data.

The time at which each point is traversed is calculated taking into account the distance between the points, the acceleration at the beginning, and the deceleration at the end.

This type of spline is suitable for motion where the total time to complete the spline is important, and there is no sharp corner in the given point data. If there is a sharp corner in the point data, one or more commanded axes may undergo
high acceleration, even if the velocity along the spline is relatively constant. At these sharp corners, the velocity may also suddenly and momentarily increase or decrease.

The first point will automatically be set to the current position of the commanded axes, and does not need to be passed to this function. If the first point passed to this function is equal to the current position of the commanded axes,
that point will be ignored.

When stopping the spline motion using the Stop function, the interpolating axes will decelerate to a stop along the spline path using the approximate maximum composite acceleration that would be applied to the axes when executing the spline
command.

The minimum time between points is 1 microsecond (1e-3 milliseconds). Exceeding this limit will cause the TimeBetweenPointsTooClose error to be returned.

The minimum distance between points is 1e-6 user units. If there are consecutive points with less than this distance, the latter point will be ignored. If this causes the number of points to be less than 2 (excluding the first point), the
PointCountBelowMinimum error will be returned.

See also Spline


## 继承说明 9



Source: classwmx3_api_1_1_adv_motion.html#a1695514a60dc12ca6fcc8b68c85967ac

Start a triggered cubic spline motion command with multiple trigger events in which the total time to complete the spline is specified. The point positions are specified as absolute positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a TotalTimeSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pTriggerEvents A pointer to an object of the
TriggerEvents class that contains the trigger events.

Remarks

During a cubic spline motion, the commanded axes will traverse each point, completing the spline using the specified total time. The velocities and accelerations of the commanded axes will be continuous throughout the entire motion, so the
resulting path will be smooth. The velocity along the spline will be relatively constant, so one or more commanded axes may undergo high acceleration if there is a sharp corner in the given point data.

The time at which each point is traversed is calculated taking into account the distance between the points, the acceleration at the beginning, and the deceleration at the end.

This type of spline is suitable for motion where the total time to complete the spline is important, and there is no sharp corner in the given point data. If there is a sharp corner in the point data, one or more commanded axes may undergo
high acceleration, even if the velocity along the spline is relatively constant. At these sharp corners, the velocity may also suddenly and momentarily increase or decrease.

The first point will automatically be set to the current position of the commanded axes, and does not need to be passed to this function. If the first point passed to this function is equal to the current position of the commanded axes,
that point will be ignored.

When stopping the spline motion using the Stop function, the interpolating axes will decelerate to a stop along the spline path using the approximate maximum composite acceleration that would be applied to the axes when executing the spline
command.

The minimum time between points is 1 microsecond (1e-3 milliseconds). Exceeding this limit will cause the TimeBetweenPointsTooClose error to be returned.

The minimum distance between points is 1e-6 user units. If there are consecutive points with less than this distance, the latter point will be ignored. If this causes the number of points to be less than 2 (excluding the first point), the
PointCountBelowMinimum error will be returned.

The motion will begin when the specified multi-event trigger condition is satisfied.

See also Spline , Trigger Events


## 继承说明 10



Source: classwmx3_api_1_1_adv_motion.html#a2cb56a8a1a995f6fccd2d4a79a81e257

Start a cubic spline motion command in which the spline is traversed while staying within the specified velocity and acceleration limits for each axis. The point positions are specified as absolute positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a VelAccLimitedSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that
is passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints.

Remarks

During a cubic spline motion, the commanded axes will traverse each point, traveling along the spline at the specified velocity and acceleration, while staying within the velocity and acceleration limits of each individual axis.

This type of spline is suitable for point data containing sharp corners. Each axis will decelerate at corners to stay within the velocity and acceleration limits of that axis. The entire spline is considered when calculating the
deceleration, so the axes may start to decelerate from several points before the sharp corner. The deceleration is optimized so that the spline will be traversed in approximately the shortest amount of time possible with the given velocity
and acceleration constraints.

Because the velocities and accelerations along the spline are sampled at certain non-constant intervals (that are typically greater than one cycle), there will be some approximation and the velocities and accelerations during some cycles
may exceed the specified composite values or the limits by a small percentage. Increasing the sample count can improve the accuracy of the velocity and acceleration limits.

The first point will automatically be set to the current position of the commanded axes, and does not need to be passed to this function. If the first point passed to this function is equal to the current position of the commanded axes,
that point will be ignored.

When stopping the spline motion using the Stop function, the interpolating axes will decelerate to a stop along the spline path using the approximate maximum composite acceleration that would be applied to the axes when executing the spline
command.

The minimum time between points is 1 microsecond (1e-3 milliseconds). Exceeding this limit will cause the TimeBetweenPointsTooClose error to be returned.

The minimum distance between points is 1e-6 user units. If there are consecutive points with less than this distance, the latter point will be ignored. If this causes the number of points to be less than 2 (excluding the first point), the
PointCountBelowMinimum error will be returned.

If a large value is specified for the sampleMultiplier parameter, the time and distance between points will become smaller from the added sample points, and may cause the TimeBetweenPointsTooClose or DistanceBetweenPointsTooClose errors to
be returned. If this occurs, reduce the sampleMultiplier .

See also Spline


## 继承说明 12



Source: classwmx3_api_1_1_adv_motion.html#a248f9e09dd57f9d2db7bad7b4a89adb5

Start a triggered cubic spline motion command with multiple trigger events in which the spline is traversed while staying within the specified velocity and acceleration limits for each axis. The point positions are specified as absolute
positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a VelAccLimitedSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that
is passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pTriggerEvents A pointer to an object of the
TriggerEvents class that contains the trigger events.

Remarks

During a cubic spline motion, the commanded axes will traverse each point, traveling along the spline at the specified velocity and acceleration, while staying within the velocity and acceleration limits of each individual axis.

This type of spline is suitable for point data containing sharp corners. Each axis will decelerate at corners to stay within the velocity and acceleration limits of that axis. The entire spline is considered when calculating the
deceleration, so the axes may start to decelerate from several points before the sharp corner. The deceleration is optimized so that the spline will be traversed in approximately the shortest amount of time possible with the given velocity
and acceleration constraints.

Because the velocities and accelerations along the spline are sampled at certain non-constant intervals (that are typically greater than one cycle), there will be some approximation and the velocities and accelerations during some cycles
may exceed the specified composite values or the limits by a small percentage. Increasing the sample count can improve the accuracy of the velocity and acceleration limits.

The first point will automatically be set to the current position of the commanded axes, and does not need to be passed to this function. If the first point passed to this function is equal to the current position of the commanded axes,
that point will be ignored.

When stopping the spline motion using the Stop function, the interpolating axes will decelerate to a stop along the spline path using the approximate maximum composite acceleration that would be applied to the axes when executing the spline
command.

The minimum time between points is 1 microsecond (1e-3 milliseconds). Exceeding this limit will cause the TimeBetweenPointsTooClose error to be returned.

The minimum distance between points is 1e-6 user units. If there are consecutive points with less than this distance, the latter point will be ignored. If this causes the number of points to be less than 2 (excluding the first point), the
PointCountBelowMinimum error will be returned.

If a large value is specified for the sampleMultiplier parameter, the time and distance between points will become smaller from the added sample points, and may cause the TimeBetweenPointsTooClose or DistanceBetweenPointsTooClose errors to
be returned. If this occurs, reduce the sampleMultiplier .

The motion will begin when the specified multi-event trigger condition is satisfied.

See also Spline , Trigger Events
