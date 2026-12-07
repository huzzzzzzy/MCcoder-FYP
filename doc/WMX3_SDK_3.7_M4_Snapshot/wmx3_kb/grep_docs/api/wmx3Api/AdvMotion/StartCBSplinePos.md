# wmx3Api::AdvMotion::StartCBSplinePos

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::StartCBSplinePos
- StartCBSplinePos
- wmx3Api::AdvMotion
- WMX3APIFUNC StartCBSplinePos(int channel, TotalTimeSplineCommand *pSplineCommand, unsigned int numPoints, SplinePoint *pPoint);
- WMX3APIFUNC StartCBSplinePos(int channel, ProfileSplineCommand *pSplineCommand, unsigned int numPoints, SplinePoint *pPoint);
- WMX3APIFUNC StartCBSplinePos(int channel, VelAccLimitedSplineCommand *pSplineCommand, unsigned int numPoints, SplinePoint *pPoint);

## Signatures

```cpp
WMX3APIFUNC StartCBSplinePos ( int channel , PointTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , double * pPointTimeMilliseconds )
```

```cpp
WMX3APIFUNC StartCBSplinePos ( int channel , TotalTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint )
```

```cpp
WMX3APIFUNC StartCBSplinePos ( int channel , ProfileSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint )
```

```cpp
WMX3APIFUNC StartCBSplinePos ( int channel , VelAccLimitedSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint )
```

```cpp
WMX3APIFUNC StartCBSplinePos ( int channel , PointTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , double * pPointTimeMilliseconds , Trigger * pTrigger )
```

```cpp
WMX3APIFUNC StartCBSplinePos ( int channel , TotalTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , Trigger * pTrigger )
```

```cpp
WMX3APIFUNC StartCBSplinePos ( int channel , ProfileSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , Trigger * pTrigger )
```

```cpp
WMX3APIFUNC StartCBSplinePos ( int channel , VelAccLimitedSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , Trigger * pTrigger )
```

```cpp
WMX3APIFUNC StartCBSplinePos ( int channel , PointTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , double * pPointTimeMilliseconds , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartCBSplinePos ( int channel , TotalTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartCBSplinePos ( int channel , ProfileSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartCBSplinePos ( int channel , VelAccLimitedSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , TriggerEvents * pTriggerEvents )
```

## Overload 1

```cpp
WMX3APIFUNC StartCBSplinePos ( int channel , PointTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , double * pPointTimeMilliseconds )
```

Source: classwmx3_api_1_1_adv_motion.html#a8ea96a80f09001ff28993914f842322f

Start a cubic basis spline motion command in which the time at each point is specified. The point positions are specified as absolute positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a PointTimeSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pPointTimeMilliseconds An array of doubles that
contain the spline time data. The N-th index of the array specifies the time data of the N-th index of the pPoint array. The length of the array must be equal to numPoints. The times are specified in units of milliseconds.

Remarks

This function is similar to the StartCSplinePos function, except the specified points are not necessarily traversed (except for the first point and last point). Instead, the spline path will be pulled toward each point so that it travels
close to that point.

See also Spline

## Overload 2

```cpp
WMX3APIFUNC StartCBSplinePos ( int channel , PointTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , double * pPointTimeMilliseconds , Trigger * pTrigger )
```

Source: classwmx3_api_1_1_adv_motion.html#a948afd89383de260a737899648d4dcbc

Start a triggered cubic basis spline motion command in which the time at each point is specified. The point positions are specified as absolute positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a PointTimeSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pPointTimeMilliseconds An array of doubles that
contain the spline time data. The N-th index of the array specifies the time data of the N-th index of the pPoint array. The length of the array must be equal to numPoints. The times are specified in units of milliseconds. [in] pTrigger A
pointer to an object of the Trigger class that specifies the trigger condition.

Remarks

This function is similar to the StartCSplinePos function, except the specified points are not necessarily traversed (except for the first point and last point). Instead, the spline path will be pulled toward each point so that it travels
close to that point.

The motion will begin when the specified trigger condition is satisfied.

See also Spline , Trigger Motion

## Overload 3

```cpp
WMX3APIFUNC StartCBSplinePos ( int channel , PointTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , double * pPointTimeMilliseconds , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_adv_motion.html#a00f1fab12232126cb46d817bcf539b72

Start a triggered cubic basis spline motion command with multiple trigger events in which the time at each point is specified. The point positions are specified as absolute positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a PointTimeSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pPointTimeMilliseconds An array of doubles that
contain the spline time data. The N-th index of the array specifies the time data of the N-th index of the pPoint array. The length of the array must be equal to numPoints. The times are specified in units of milliseconds. [in]
pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events.

Remarks

This function is similar to the StartCSplinePos function, except the specified points are not necessarily traversed (except for the first point and last point). Instead, the spline path will be pulled toward each point so that it travels
close to that point.

The motion will begin when the specified multi-event trigger condition is satisfied.

See also Spline , Trigger Events

## Overload 4

```cpp
WMX3APIFUNC StartCBSplinePos ( int channel , ProfileSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint )
```

Source: classwmx3_api_1_1_adv_motion.html#aea17f8a71f857e0060d7853bad29c7a8

Start a cubic basis spline motion command in which the spline is traversed using a motion profile. The point positions are specified as absolute positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a ProfileSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints.

Remarks

This function is similar to the StartCSplinePos function, except the specified points are not necessarily traversed (except for the first point and last point). Instead, the spline path will be pulled toward each point so that it travels
close to that point.

See also Spline

## Overload 5

```cpp
WMX3APIFUNC StartCBSplinePos ( int channel , ProfileSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , Trigger * pTrigger )
```

Source: classwmx3_api_1_1_adv_motion.html#abe178de2c051e3327c0b5d041e245256

Start a triggered cubic basis spline motion command in which the spline is traversed using a motion profile. The point positions are specified as absolute positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a ProfileSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pTrigger A pointer to an object of the Trigger
class that specifies the trigger condition.

Remarks

This function is similar to the StartCSplinePos function, except the specified points are not necessarily traversed (except for the first point and last point). Instead, the spline path will be pulled toward each point so that it travels
close to that point.

The motion will begin when the specified trigger condition is satisfied.

See also Spline , Trigger Motion

## Overload 6

```cpp
WMX3APIFUNC StartCBSplinePos ( int channel , ProfileSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_adv_motion.html#a1f2bd27e30dae99f877aa84bfd5499c8

Start a triggered cubic basis spline motion command with multiple trigger events in which the spline is traversed using a motion profile. The point positions are specified as absolute positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a ProfileSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pTriggerEvents A pointer to an object of the
TriggerEvents class that contains the trigger events.

Remarks

This function is similar to the StartCSplinePos function, except the specified points are not necessarily traversed (except for the first point and last point). Instead, the spline path will be pulled toward each point so that it travels
close to that point.

The motion will begin when the specified multi-event trigger condition is satisfied.

See also Spline , Trigger Events

## Overload 7

```cpp
WMX3APIFUNC StartCBSplinePos ( int channel , TotalTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint )
```

Source: classwmx3_api_1_1_adv_motion.html#a5a49a636dadd72244ea988ca2590f371

Start a cubic basis spline motion command in which the total time to complete the spline is specified. The point positions are specified as absolute positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a TotalTimeSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints.

Remarks

This function is similar to the StartCSplinePos function, except the specified points are not necessarily traversed (except for the first point and last point). Instead, the spline path will be pulled toward each point so that it travels
close to that point.

See also Spline

## Overload 8

```cpp
WMX3APIFUNC StartCBSplinePos ( int channel , TotalTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , Trigger * pTrigger )
```

Source: classwmx3_api_1_1_adv_motion.html#a166cd9786764b212686b551713c3c64f

Start a triggered cubic basis spline motion command in which the total time to complete the spline is specified. The point positions are specified as absolute positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a TotalTimeSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pTrigger A pointer to an object of the Trigger
class that specifies the trigger condition.

Remarks

This function is similar to the StartCSplinePos function, except the specified points are not necessarily traversed (except for the first point and last point). Instead, the spline path will be pulled toward each point so that it travels
close to that point.

The motion will begin when the specified trigger condition is satisfied.

See also Spline , Trigger Motion

## Overload 9

```cpp
WMX3APIFUNC StartCBSplinePos ( int channel , TotalTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_adv_motion.html#a920971273cfe68c636939fb171b8562a

Start a triggered cubic basis spline motion command with multiple trigger events in which the total time to complete the spline is specified. The point positions are specified as absolute positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a TotalTimeSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pTriggerEvents A pointer to an object of the
TriggerEvents class that contains the trigger events.

Remarks

This function is similar to the StartCSplinePos function, except the specified points are not necessarily traversed (except for the first point and last point). Instead, the spline path will be pulled toward each point so that it travels
close to that point.

The motion will begin when the specified multi-event trigger condition is satisfied.

See also Spline , Trigger Events

## Overload 10

```cpp
WMX3APIFUNC StartCBSplinePos ( int channel , VelAccLimitedSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint )
```

Source: classwmx3_api_1_1_adv_motion.html#a1ad19ba1bcd4df28369249dca2f25675

Start a cubic basis spline motion command in which the spline is traversed while staying within the specified velocity and acceleration limits for each axis. The point positions are specified as absolute positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a VelAccLimitedSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that
is passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints.

Remarks

This function is similar to the StartCSplinePos function, except the specified points are not necessarily traversed (except for the first point and last point). Instead, the spline path will be pulled toward each point so that it travels
close to that point.

See also Spline

## Overload 11

```cpp
WMX3APIFUNC StartCBSplinePos ( int channel , VelAccLimitedSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , Trigger * pTrigger )
```

Source: classwmx3_api_1_1_adv_motion.html#afccc400ce02dcf59fc62c3927824410b

Start a triggered cubic basis spline motion command in which the spline is traversed while staying within the specified velocity and acceleration limits for each axis. The point positions are specified as absolute positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a VelAccLimitedSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that
is passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pTrigger A pointer to an object of the
Trigger class that specifies the trigger condition.

Remarks

This function is similar to the StartCSplinePos function, except the specified points are not necessarily traversed (except for the first point and last point). Instead, the spline path will be pulled toward each point so that it travels
close to that point.

The motion will begin when the specified trigger condition is satisfied.

See also Spline , Trigger Motion

## Overload 12

```cpp
WMX3APIFUNC StartCBSplinePos ( int channel , VelAccLimitedSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_adv_motion.html#ab95e950d2c8343325289368e9fe7c494

Start a triggered cubic basis spline motion command with multiple trigger events in which the spline is traversed while staying within the specified velocity and acceleration limits for each axis. The point positions are specified as
absolute positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a VelAccLimitedSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that
is passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pTriggerEvents A pointer to an object of the
TriggerEvents class that contains the trigger events.

Remarks

This function is similar to the StartCSplinePos function, except the specified points are not necessarily traversed (except for the first point and last point). Instead, the spline path will be pulled toward each point so that it travels
close to that point.

The motion will begin when the specified multi-event trigger condition is satisfied.

See also Spline , Trigger Events
