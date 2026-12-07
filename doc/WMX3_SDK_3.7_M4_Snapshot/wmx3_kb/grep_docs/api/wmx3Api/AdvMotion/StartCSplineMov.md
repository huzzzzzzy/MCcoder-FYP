# wmx3Api::AdvMotion::StartCSplineMov

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::StartCSplineMov
- StartCSplineMov
- wmx3Api::AdvMotion
- WMX3APIFUNC StartCSplineMov(int channel, TotalTimeSplineCommand *pSplineCommand, unsigned int numPoints, SplinePoint *pPoint);
- WMX3APIFUNC StartCSplineMov(int channel, ProfileSplineCommand *pSplineCommand, unsigned int numPoints, SplinePoint *pPoint);
- WMX3APIFUNC StartCSplineMov(int channel, VelAccLimitedSplineCommand *pSplineCommand, unsigned int numPoints, SplinePoint *pPoint);

## Signatures

```cpp
WMX3APIFUNC StartCSplineMov ( int channel , PointTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , double * pPointTimeMilliseconds )
```

```cpp
WMX3APIFUNC StartCSplineMov ( int channel , TotalTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint )
```

```cpp
WMX3APIFUNC StartCSplineMov ( int channel , ProfileSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint )
```

```cpp
WMX3APIFUNC StartCSplineMov ( int channel , VelAccLimitedSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint )
```

```cpp
WMX3APIFUNC StartCSplineMov ( int channel , PointTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , double * pPointTimeMilliseconds , Trigger * pTrigger )
```

```cpp
WMX3APIFUNC StartCSplineMov ( int channel , TotalTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , Trigger * pTrigger )
```

```cpp
WMX3APIFUNC StartCSplineMov ( int channel , ProfileSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , Trigger * pTrigger )
```

```cpp
WMX3APIFUNC StartCSplineMov ( int channel , VelAccLimitedSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , Trigger * pTrigger )
```

```cpp
WMX3APIFUNC StartCSplineMov ( int channel , PointTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , double * pPointTimeMilliseconds , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartCSplineMov ( int channel , TotalTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartCSplineMov ( int channel , ProfileSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartCSplineMov ( int channel , VelAccLimitedSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , TriggerEvents * pTriggerEvents )
```

## Overload 1

```cpp
WMX3APIFUNC StartCSplineMov ( int channel , PointTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , double * pPointTimeMilliseconds )
```

Source: classwmx3_api_1_1_adv_motion.html#ac9c57c1b837a983da575262773f37213

Start a cubic spline motion command in which the time at each point is specified. The point positions are specified as relative positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a PointTimeSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pPointTimeMilliseconds An array of doubles that
contain the spline time data. The N-th index of the array specifies the time data of the N-th index of the pPoint array. The length of the array must be equal to numPoints. The times are specified in units of milliseconds.

Remarks

This is a relative position version of the StartCSplinePos function, where all point positions are specified relative to the command positions of the commanded axes at the time that this function is executed.

See also Spline

## Overload 2

```cpp
WMX3APIFUNC StartCSplineMov ( int channel , PointTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , double * pPointTimeMilliseconds , Trigger * pTrigger )
```

Source: classwmx3_api_1_1_adv_motion.html#a5e936a24be7a236be8e33896ef3a6e46

Start a triggered cubic spline motion command in which the time at each point is specified. The point positions are specified as relative positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a PointTimeSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pPointTimeMilliseconds An array of doubles that
contain the spline time data. The N-th index of the array specifies the time data of the N-th index of the pPoint array. The length of the array must be equal to numPoints. The times are specified in units of milliseconds. [in] pTrigger A
pointer to an object of the Trigger class that specifies the trigger condition.

Remarks

This is a relative position version of the StartCSplinePos function, where all point positions are specified relative to the command positions of the commanded axes at the time that this function is executed.

The motion will begin when the specified trigger condition is satisfied.

See also Spline , Trigger Motion

## Overload 3

```cpp
WMX3APIFUNC StartCSplineMov ( int channel , PointTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , double * pPointTimeMilliseconds , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_adv_motion.html#ac7a20565462686b12975060b02aaa8ba

Start a triggered cubic spline motion command with multiple trigger events in which the time at each point is specified. The point positions are specified as relative positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a PointTimeSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pPointTimeMilliseconds An array of doubles that
contain the spline time data. The N-th index of the array specifies the time data of the N-th index of the pPoint array. The length of the array must be equal to numPoints. The times are specified in units of milliseconds. [in]
pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events.

Remarks

This is a relative position version of the StartCSplinePos function, where all point positions are specified relative to the command positions of the commanded axes at the time that this function is executed.

The motion will begin when the specified multi-event trigger condition is satisfied.

See also Spline , Trigger Events

## Overload 4

```cpp
WMX3APIFUNC StartCSplineMov ( int channel , ProfileSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint )
```

Source: classwmx3_api_1_1_adv_motion.html#ac6133ebfe01a5ccff8c07cf626442c7d

Start a cubic spline motion command in which the spline is traversed using a motion profile. The point positions are specified as relative positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a ProfileSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints.

Remarks

This is a relative position version of the StartCSplinePos function, where all point positions are specified relative to the command positions of the commanded axes at the time that this function is executed.

See also Spline

## Overload 5

```cpp
WMX3APIFUNC StartCSplineMov ( int channel , ProfileSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , Trigger * pTrigger )
```

Source: classwmx3_api_1_1_adv_motion.html#a2b30d50fa0679f5a6fbc4921e7e6b34d

Start a triggered cubic spline motion command in which the spline is traversed using a motion profile. The point positions are specified as relative positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a ProfileSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pTrigger A pointer to an object of the Trigger
class that specifies the trigger condition.

Remarks

This is a relative position version of the StartCSplinePos function, where all point positions are specified relative to the command positions of the commanded axes at the time that this function is executed.

The motion will begin when the specified trigger condition is satisfied.

See also Spline , Trigger Motion

## Overload 6

```cpp
WMX3APIFUNC StartCSplineMov ( int channel , ProfileSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_adv_motion.html#ad428a13475a1fcfeb734ea4df1f7c179

Start a triggered cubic spline motion command with multiple trigger events in which the spline is traversed using a motion profile. The point positions are specified as relative positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a ProfileSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pTriggerEvents A pointer to an object of the
TriggerEvents class that contains the trigger events.

Remarks

This is a relative position version of the StartCSplinePos function, where all point positions are specified relative to the command positions of the commanded axes at the time that this function is executed.

The motion will begin when the specified multi-event trigger condition is satisfied.

See also Spline , Trigger Events

## Overload 7

```cpp
WMX3APIFUNC StartCSplineMov ( int channel , TotalTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint )
```

Source: classwmx3_api_1_1_adv_motion.html#a880fc035e9643b3eeacbecd2664312c3

Start a cubic spline motion command in which the total time to complete the spline is specified. The point positions are specified as relative positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a TotalTimeSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints.

Remarks

This is a relative position version of the StartCSplinePos function, where all point positions are specified relative to the command positions of the commanded axes at the time that this function is executed.

See also Spline

## Overload 8

```cpp
WMX3APIFUNC StartCSplineMov ( int channel , TotalTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , Trigger * pTrigger )
```

Source: classwmx3_api_1_1_adv_motion.html#afa7a352beeead8fc70dd52f03a08f90e

Start a triggered cubic spline motion command in which the total time to complete the spline is specified. The point positions are specified as relative positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a TotalTimeSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pTrigger A pointer to an object of the Trigger
class that specifies the trigger condition.

Remarks

This is a relative position version of the StartCSplinePos function, where all point positions are specified relative to the command positions of the commanded axes at the time that this function is executed.

The motion will begin when the specified trigger condition is satisfied.

See also Spline , Trigger Motion

## Overload 9

```cpp
WMX3APIFUNC StartCSplineMov ( int channel , TotalTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_adv_motion.html#ad8f6eeb91c8189aee19fd56abbffa50c

Start a triggered cubic spline motion command with multiple trigger events in which the total time to complete the spline is specified. The point positions are specified as relative positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a TotalTimeSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that is
passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pTriggerEvents A pointer to an object of the
TriggerEvents class that contains the trigger events.

Remarks

This is a relative position version of the StartCSplinePos function, where all point positions are specified relative to the command positions of the commanded axes at the time that this function is executed.

The motion will begin when the specified multi-event trigger condition is satisfied.

See also Spline , Trigger Events

## Overload 10

```cpp
WMX3APIFUNC StartCSplineMov ( int channel , VelAccLimitedSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint )
```

Source: classwmx3_api_1_1_adv_motion.html#aebd9d1b7907b366e3bfb3bfdd9461f12

Start a cubic spline motion command in which the spline is traversed while staying within the specified velocity and acceleration limits for each axis. The point positions are specified as relative positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a VelAccLimitedSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that
is passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints.

Remarks

This is a relative position version of the StartCSplinePos function, where all point positions are specified relative to the command positions of the commanded axes at the time that this function is executed.

See also Spline

## Overload 11

```cpp
WMX3APIFUNC StartCSplineMov ( int channel , VelAccLimitedSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , Trigger * pTrigger )
```

Source: classwmx3_api_1_1_adv_motion.html#a45bd6bb42a8dacc5fbc9b62ace86c4fe

Start a triggered cubic spline motion command in which the spline is traversed while staying within the specified velocity and acceleration limits for each axis. The point positions are specified as relative positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a VelAccLimitedSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that
is passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pTrigger A pointer to an object of the
Trigger class that specifies the trigger condition.

Remarks

This is a relative position version of the StartCSplinePos function, where all point positions are specified relative to the command positions of the commanded axes at the time that this function is executed.

The motion will begin when the specified trigger condition is satisfied.

See also Spline , Trigger Motion

## Overload 12

```cpp
WMX3APIFUNC StartCSplineMov ( int channel , VelAccLimitedSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_adv_motion.html#afeb35daf6320aef9cb002b9c8dead9f9

Start a triggered cubic spline motion command with multiple trigger events in which the spline is traversed while staying within the specified velocity and acceleration limits for each axis. The point positions are specified as relative
positions.

Parameters [in] channel The spline channel to execute the spline motion command. [in] pSplineCommand A pointer to a VelAccLimitedSplineCommand that contains the spline parameters. [in] numPoints The number of points in the pPoint array that
is passed to this function. This value must be at least 2. [in] pPoint An array of SplinePoint objects that contain the spline point data. The length of the array must be equal to numPoints. [in] pTriggerEvents A pointer to an object of the
TriggerEvents class that contains the trigger events.

Remarks

This is a relative position version of the StartCSplinePos function, where all point positions are specified relative to the command positions of the commanded axes at the time that this function is executed.

The motion will begin when the specified multi-event trigger condition is satisfied.

See also Spline , Trigger Events
