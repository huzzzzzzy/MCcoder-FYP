# wmx3Api::AdvMotion::StartCBSplineMov

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::StartCBSplineMov
- StartCBSplineMov
- wmx3Api::AdvMotion
- WMX3APIFUNC StartCBSplineMov(int channel, TotalTimeSplineCommand *pSplineCommand, unsigned int numPoints, SplinePoint *pPoint);
- WMX3APIFUNC StartCBSplineMov(int channel, ProfileSplineCommand *pSplineCommand, unsigned int numPoints, SplinePoint *pPoint);
- WMX3APIFUNC StartCBSplineMov(int channel, VelAccLimitedSplineCommand *pSplineCommand, unsigned int numPoints, SplinePoint *pPoint);

## Signatures

```cpp
WMX3APIFUNC StartCBSplineMov ( int channel , PointTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , double * pPointTimeMilliseconds )
```

```cpp
WMX3APIFUNC StartCBSplineMov ( int channel , TotalTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint )
```

```cpp
WMX3APIFUNC StartCBSplineMov ( int channel , ProfileSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint )
```

```cpp
WMX3APIFUNC StartCBSplineMov ( int channel , VelAccLimitedSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint )
```

```cpp
WMX3APIFUNC StartCBSplineMov ( int channel , PointTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , double * pPointTimeMilliseconds , Trigger * pTrigger )
```

```cpp
WMX3APIFUNC StartCBSplineMov ( int channel , TotalTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , Trigger * pTrigger )
```

```cpp
WMX3APIFUNC StartCBSplineMov ( int channel , ProfileSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , Trigger * pTrigger )
```

```cpp
WMX3APIFUNC StartCBSplineMov ( int channel , VelAccLimitedSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , Trigger * pTrigger )
```

```cpp
WMX3APIFUNC StartCBSplineMov ( int channel , PointTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , double * pPointTimeMilliseconds , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartCBSplineMov ( int channel , TotalTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartCBSplineMov ( int channel , ProfileSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartCBSplineMov ( int channel , VelAccLimitedSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , TriggerEvents * pTriggerEvents )
```

## Overload 1

```cpp
WMX3APIFUNC StartCBSplineMov ( int channel , PointTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , double * pPointTimeMilliseconds )
```

Source: classwmx3_api_1_1_adv_motion.html#addf68595c647a1ecec245ab591ac1ade

Start a cubic basis spline motion command in which the time at each point is specified. The point positions are specified as relative positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a PointTimeSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pPointTimeMilliseconds An array of doubles that
contain the spline time data. The N-th index of the array specifies the time data of the N-th index of the pPoint array. The length of the array must be equal to numPoints. The times are specified in units of milliseconds.

Remarks

This function is similar to the StartCSplineMov function, except the specified points are not necessarily traversed (except for the first point and last point). Instead, the spline path will be pulled toward each point so that it travels
close to that point.

See also Spline

## Overload 2

```cpp
WMX3APIFUNC StartCBSplineMov ( int channel , PointTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , double * pPointTimeMilliseconds , Trigger * pTrigger )
```

Source: classwmx3_api_1_1_adv_motion.html#ad80141049d325648794deaf954b45839

Start a triggered cubic basis spline motion command in which the time at each point is specified. The point positions are specified as relative positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a PointTimeSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pPointTimeMilliseconds An array of doubles that
contain the spline time data. The N-th index of the array specifies the time data of the N-th index of the pPoint array. The length of the array must be equal to numPoints. The times are specified in units of milliseconds. [in] pTrigger A
pointer to an object of the Trigger class that specifies the trigger condition.

Remarks

This function is similar to the StartCSplineMov function, except the specified points are not necessarily traversed (except for the first point and last point). Instead, the spline path will be pulled toward each point so that it travels
close to that point.

The motion will begin when the specified trigger condition is satisfied.

See also Spline , Trigger Motion

## Overload 3

```cpp
WMX3APIFUNC StartCBSplineMov ( int channel , PointTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , double * pPointTimeMilliseconds , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_adv_motion.html#a1fd5798efbafdd026990916ae2cf7e61

Start a triggered cubic basis spline motion command with multiple trigger events in which the time at each point is specified. The point positions are specified as relative positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a PointTimeSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pPointTimeMilliseconds An array of doubles that
contain the spline time data. The N-th index of the array specifies the time data of the N-th index of the pPoint array. The length of the array must be equal to numPoints. The times are specified in units of milliseconds. [in]
pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events.

Remarks

This function is similar to the StartCSplineMov function, except the specified points are not necessarily traversed (except for the first point and last point). Instead, the spline path will be pulled toward each point so that it travels
close to that point.

The motion will begin when the specified multi-event trigger condition is satisfied.

See also Spline , Trigger Events

## Overload 4

```cpp
WMX3APIFUNC StartCBSplineMov ( int channel , ProfileSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint )
```

Source: classwmx3_api_1_1_adv_motion.html#aee95eaa490d706e4a721a895ba9bf107

Start a cubic basis spline motion command in which the spline is traversed using a motion profile. The point positions are specified as relative positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a ProfileSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints.

Remarks

This function is similar to the StartCSplineMov function, except the specified points are not necessarily traversed (except for the first point and last point). Instead, the spline path will be pulled toward each point so that it travels
close to that point.

See also Spline

## Overload 5

```cpp
WMX3APIFUNC StartCBSplineMov ( int channel , ProfileSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , Trigger * pTrigger )
```

Source: classwmx3_api_1_1_adv_motion.html#a2267d327493b4a445bc558ca2c8bea6a

Start a triggered cubic basis spline motion command in which the spline is traversed using a motion profile. The point positions are specified as relative positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a ProfileSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pTrigger A pointer to an object of the Trigger
class that specifies the trigger condition.

Remarks

This function is similar to the StartCSplineMov function, except the specified points are not necessarily traversed (except for the first point and last point). Instead, the spline path will be pulled toward each point so that it travels
close to that point.

The motion will begin when the specified trigger condition is satisfied.

See also Spline , Trigger Motion

## Overload 6

```cpp
WMX3APIFUNC StartCBSplineMov ( int channel , ProfileSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_adv_motion.html#ad6cd2a949d17da465b335b04b73fd7e6

Start a triggered cubic basis spline motion command with multiple trigger events in which the spline is traversed using a motion profile. The point positions are specified as relative positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a ProfileSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pTriggerEvents A pointer to an object of the
TriggerEvents class that contains the trigger events.

Remarks

This function is similar to the StartCSplineMov function, except the specified points are not necessarily traversed (except for the first point and last point). Instead, the spline path will be pulled toward each point so that it travels
close to that point.

The motion will begin when the specified multi-event trigger condition is satisfied.

See also Spline , Trigger Events

## Overload 7

```cpp
WMX3APIFUNC StartCBSplineMov ( int channel , TotalTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint )
```

Source: classwmx3_api_1_1_adv_motion.html#a9d693e033f8d5c5f0c58cc0dbb92b14b

Start a cubic basis spline motion command in which the total time to complete the spline is specified. The point positions are specified as relative positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a TotalTimeSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints.

Remarks

This function is similar to the StartCSplineMov function, except the specified points are not necessarily traversed (except for the first point and last point). Instead, the spline path will be pulled toward each point so that it travels
close to that point.

See also Spline

## Overload 8

```cpp
WMX3APIFUNC StartCBSplineMov ( int channel , TotalTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , Trigger * pTrigger )
```

Source: classwmx3_api_1_1_adv_motion.html#a427534c53293a5fa026dd1c66f315650

Start a triggered cubic basis spline motion command in which the total time to complete the spline is specified. The point positions are specified as relative positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a TotalTimeSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pTrigger A pointer to an object of the Trigger
class that specifies the trigger condition.

Remarks

This function is similar to the StartCSplineMov function, except the specified points are not necessarily traversed (except for the first point and last point). Instead, the spline path will be pulled toward each point so that it travels
close to that point.

The motion will begin when the specified trigger condition is satisfied.

See also Spline , Trigger Motion

## Overload 9

```cpp
WMX3APIFUNC StartCBSplineMov ( int channel , TotalTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_adv_motion.html#af9477bce289d942f6df26d25ac03fc8f

Start a triggered cubic basis spline motion command with multiple trigger events in which the total time to complete the spline is specified. The point positions are specified as relative positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a TotalTimeSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pTriggerEvents A pointer to an object of the
TriggerEvents class that contains the trigger events.

Remarks

This function is similar to the StartCSplineMov function, except the specified points are not necessarily traversed (except for the first point and last point). Instead, the spline path will be pulled toward each point so that it travels
close to that point.

The motion will begin when the specified multi-event trigger condition is satisfied.

See also Spline , Trigger Events

## Overload 10

```cpp
WMX3APIFUNC StartCBSplineMov ( int channel , VelAccLimitedSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint )
```

Source: classwmx3_api_1_1_adv_motion.html#a41b8c54bdf666f96fd7be379a457d0f5

Start a cubic basis spline motion command in which the spline is traversed while staying within the specified velocity and acceleration limits for each axis. The point positions are specified as relative positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a VelAccLimitedSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that
is passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints.

Remarks

This function is similar to the StartCSplineMov function, except the specified points are not necessarily traversed (except for the first point and last point). Instead, the spline path will be pulled toward each point so that it travels
close to that point.

See also Spline

## Overload 11

```cpp
WMX3APIFUNC StartCBSplineMov ( int channel , VelAccLimitedSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , Trigger * pTrigger )
```

Source: classwmx3_api_1_1_adv_motion.html#a5f1e1af7c4c613f2b55b8c24e126289d

Start a triggered cubic basis spline motion command in which the spline is traversed while staying within the specified velocity and acceleration limits for each axis. The point positions are specified as relative positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a VelAccLimitedSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that
is passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pTrigger A pointer to an object of the
Trigger class that specifies the trigger condition.

Remarks

This function is similar to the StartCSplineMov function, except the specified points are not necessarily traversed (except for the first point and last point). Instead, the spline path will be pulled toward each point so that it travels
close to that point.

The motion will begin when the specified trigger condition is satisfied.

See also Spline , Trigger Motion

## Overload 12

```cpp
WMX3APIFUNC StartCBSplineMov ( int channel , VelAccLimitedSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_adv_motion.html#a3f36987f7e7b7d5818c5ccc9ca522e85

Start a triggered cubic basis spline motion command with multiple trigger events in which the spline is traversed while staying within the specified velocity and acceleration limits for each axis. The point positions are specified as
relative positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a VelAccLimitedSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that
is passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pTriggerEvents A pointer to an object of the
TriggerEvents class that contains the trigger events.

Remarks

This function is similar to the StartCSplineMov function, except the specified points are not necessarily traversed (except for the first point and last point). Instead, the spline path will be pulled toward each point so that it travels
close to that point.

The motion will begin when the specified multi-event trigger condition is satisfied.

See also Spline , Trigger Events
