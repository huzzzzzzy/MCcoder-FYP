# wmx3Api::Motion::StartCircularIntplPos

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::StartCircularIntplPos
- StartCircularIntplPos
- wmx3Api::Motion
- WMX3APIFUNC StartCircularIntplPos(CenterAndLengthCircularIntplCommand *pCircularIntplCommand);
- Motion
- WMX3APIFUNC StartCircularIntplPos(CenterAndEndCircularIntplCommand *pCircularIntplCommand);
- WMX3APIFUNC StartCircularIntplPos(ThroughAndEndCircularIntplCommand *pCircularIntplCommand);
- WMX3APIFUNC StartCircularIntplPos(LengthAndEndCircularIntplCommand *pCircularIntplCommand);
- WMX3APIFUNC StartCircularIntplPos(RadiusAndEndCircularIntplCommand *pCircularIntplCommand);
- WMX3APIFUNC StartCircularIntplPos(ThroughAndEnd3DCircularIntplCommand *pCircularIntplCommand);
- WMX3APIFUNC StartCircularIntplPos(CenterAndLengthCircularIntplCommand *pCircularIntplCommand, Trigger *pTrigger);
- WMX3APIFUNC StartCircularIntplPos(CenterAndEndCircularIntplCommand *pCircularIntplCommand, Trigger *pTrigger);
- WMX3APIFUNC StartCircularIntplPos(ThroughAndEndCircularIntplCommand *pCircularIntplCommand, Trigger *pTrigger);
- WMX3APIFUNC StartCircularIntplPos(LengthAndEndCircularIntplCommand *pCircularIntplCommand, Trigger *pTrigger);
- WMX3APIFUNC StartCircularIntplPos(RadiusAndEndCircularIntplCommand *pCircularIntplCommand, Trigger *pTrigger);
- WMX3APIFUNC StartCircularIntplPos(ThroughAndEnd3DCircularIntplCommand *pCircularIntplCommand, Trigger *pTrigger);
- WMX3APIFUNC StartCircularIntplPos(CenterAndLengthCircularIntplCommand *pCircularIntplCommand, TriggerEvents *pTriggerEvents);
- WMX3APIFUNC StartCircularIntplPos(CenterAndEndCircularIntplCommand *pCircularIntplCommand, TriggerEvents *pTriggerEvents);
- WMX3APIFUNC StartCircularIntplPos(ThroughAndEndCircularIntplCommand *pCircularIntplCommand, TriggerEvents *pTriggerEvents);
- WMX3APIFUNC StartCircularIntplPos(LengthAndEndCircularIntplCommand *pCircularIntplCommand, TriggerEvents *pTriggerEvents);
- WMX3APIFUNC StartCircularIntplPos(RadiusAndEndCircularIntplCommand *pCircularIntplCommand, TriggerEvents *pTriggerEvents);
- WMX3APIFUNC StartCircularIntplPos(ThroughAndEnd3DCircularIntplCommand *pCircularIntplCommand, TriggerEvents *pTriggerEvents);

## Signatures

```cpp
WMX3APIFUNC StartCircularIntplPos ( CenterAndLengthCircularIntplCommand * pCircularIntplCommand )
```

```cpp
WMX3APIFUNC StartCircularIntplPos ( CenterAndEndCircularIntplCommand * pCircularIntplCommand )
```

```cpp
WMX3APIFUNC StartCircularIntplPos ( ThroughAndEndCircularIntplCommand * pCircularIntplCommand )
```

```cpp
WMX3APIFUNC StartCircularIntplPos ( LengthAndEndCircularIntplCommand * pCircularIntplCommand )
```

```cpp
WMX3APIFUNC StartCircularIntplPos ( RadiusAndEndCircularIntplCommand * pCircularIntplCommand )
```

```cpp
WMX3APIFUNC StartCircularIntplPos ( ThroughAndEnd3DCircularIntplCommand * pCircularIntplCommand )
```

```cpp
WMX3APIFUNC StartCircularIntplPos ( CenterAndLengthCircularIntplCommand * pCircularIntplCommand , Trigger * pTrigger )
```

```cpp
WMX3APIFUNC StartCircularIntplPos ( CenterAndEndCircularIntplCommand * pCircularIntplCommand , Trigger * pTrigger )
```

```cpp
WMX3APIFUNC StartCircularIntplPos ( ThroughAndEndCircularIntplCommand * pCircularIntplCommand , Trigger * pTrigger )
```

```cpp
WMX3APIFUNC StartCircularIntplPos ( LengthAndEndCircularIntplCommand * pCircularIntplCommand , Trigger * pTrigger )
```

```cpp
WMX3APIFUNC StartCircularIntplPos ( RadiusAndEndCircularIntplCommand * pCircularIntplCommand , Trigger * pTrigger )
```

```cpp
WMX3APIFUNC StartCircularIntplPos ( ThroughAndEnd3DCircularIntplCommand * pCircularIntplCommand , Trigger * pTrigger )
```

```cpp
WMX3APIFUNC StartCircularIntplPos ( CenterAndLengthCircularIntplCommand * pCircularIntplCommand , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartCircularIntplPos ( CenterAndEndCircularIntplCommand * pCircularIntplCommand , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartCircularIntplPos ( ThroughAndEndCircularIntplCommand * pCircularIntplCommand , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartCircularIntplPos ( LengthAndEndCircularIntplCommand * pCircularIntplCommand , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartCircularIntplPos ( RadiusAndEndCircularIntplCommand * pCircularIntplCommand , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartCircularIntplPos ( ThroughAndEnd3DCircularIntplCommand * pCircularIntplCommand , TriggerEvents * pTriggerEvents )
```

## Overload 1

```cpp
WMX3APIFUNC StartCircularIntplPos ( CenterAndEndCircularIntplCommand * pCircularIntplCommand )
```

Source: classwmx3_api_1_1_motion.html#a9f2543a04353183f28cb68f3cb078b59

Start a circular interpolation motion command. The arc is specified by the absolute center and end positions of the arc.

Parameters [in] pCircularIntplCommand A pointer to an object of the CenterAndEndCircularIntplCommand class that contains the interpolation parameters.

Remarks

This function moves two axes in a circular arc. The absolute center position of the arc and the absolute end position of the arc are specified.

See also Center and End

## Overload 2

```cpp
WMX3APIFUNC StartCircularIntplPos ( CenterAndEndCircularIntplCommand * pCircularIntplCommand , Trigger * pTrigger )
```

Source: classwmx3_api_1_1_motion.html#a3f5559d4245f96df4e863f09e1c0c4fa

Start a triggered circular interpolation motion command. The arc is specified by the absolute center and end positions of the arc.

Parameters [in] pCircularIntplCommand A pointer to an object of the CenterAndEndCircularIntplCommand class that contains the interpolation parameters. [in] pTrigger A pointer to an object of the Trigger class that specifies the trigger
condition.

Remarks

This function moves two axes in a circular arc. The absolute center position of the arc and the absolute end position of the arc are specified. The motion will only begin when the specified trigger condition is satisfied.

See also Center and End , Trigger Motion

## Overload 3

```cpp
WMX3APIFUNC StartCircularIntplPos ( CenterAndEndCircularIntplCommand * pCircularIntplCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_motion.html#ad5fdd58d87366f00f3e9b2be93deedcc

Start a triggered circular interpolation motion command with multiple trigger events. The arc is specified by the absolute center and end positions of the arc.

Parameters [in] pCircularIntplCommand A pointer to an object of the CenterAndEndCircularIntplCommand class that contains the interpolation parameters. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the
trigger events.

Remarks

This function moves two axes in a circular arc. The absolute center position of the arc and the absolute end position of the arc are specified. The motion will only begin when the specified multi-event trigger condition is satisfied.

See also Center and End , Trigger Events

## Overload 4

```cpp
WMX3APIFUNC StartCircularIntplPos ( CenterAndLengthCircularIntplCommand * pCircularIntplCommand )
```

Source: classwmx3_api_1_1_motion.html#a9af0cada31f217dc1fd7bd57f0274d7a

Start a circular interpolation motion command. The arc is specified by the absolute center position of the arc and the arc length.

Parameters [in] pCircularIntplCommand A pointer to an object of the CenterAndLengthCircularIntplCommand class that contains the interpolation parameters.

Remarks

This function moves two axes in a circular arc. The absolute center position of the arc and the arc length are specified.

See also Center and Length

## Overload 5

```cpp
WMX3APIFUNC StartCircularIntplPos ( CenterAndLengthCircularIntplCommand * pCircularIntplCommand , Trigger * pTrigger )
```

Source: classwmx3_api_1_1_motion.html#af1f98cc1223375d25baa98472e1d5528

Start a triggered circular interpolation motion command. The arc is specified by the absolute center position of the arc and the arc length.

Parameters [in] pCircularIntplCommand A pointer to an object of the CenterAndLengthCircularIntplCommand class that contains the interpolation parameters. [in] pTrigger A pointer to an object of the Trigger class that specifies the trigger
condition.

Remarks

This function moves two axes in a circular arc. The absolute center position of the arc and the arc length are specified. The motion will only begin when the specified trigger condition is satisfied.

See also Center and Length , Trigger Motion

## Overload 6

```cpp
WMX3APIFUNC StartCircularIntplPos ( CenterAndLengthCircularIntplCommand * pCircularIntplCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_motion.html#ad30708a987fc66ddba4e6f68fec05208

Start a triggered circular interpolation motion command with multiple trigger events. The arc is specified by the absolute center position of the arc and the arc length.

Parameters [in] pCircularIntplCommand A pointer to an object of the CenterAndLengthCircularIntplCommand class that contains the interpolation parameters. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains
the trigger events.

Remarks

This function moves two axes in a circular arc. The absolute center position of the arc and the arc length are specified. The motion will only begin when the specified multi-event trigger condition is satisfied.

See also Center and Length , Trigger Events

## Overload 7

```cpp
WMX3APIFUNC StartCircularIntplPos ( LengthAndEndCircularIntplCommand * pCircularIntplCommand )
```

Source: classwmx3_api_1_1_motion.html#a9a73801d28841078369f163b446ad077

Start a circular interpolation motion command. The arc is specified by the arc length and the absolute end position of the arc.

Parameters [in] pCircularIntplCommand A pointer to an object of the LengthAndEndCircularIntplCommand class that contains the interpolation parameters.

Remarks

This function moves two axes in a circular arc. The absolute end position of the arc and the arc length are specified.

See also Length and End

## Overload 8

```cpp
WMX3APIFUNC StartCircularIntplPos ( LengthAndEndCircularIntplCommand * pCircularIntplCommand , Trigger * pTrigger )
```

Source: classwmx3_api_1_1_motion.html#a53cea7fcec63fca7364546a693b3ac82

Start a triggered circular interpolation motion command. The arc is specified by the arc length and the absolute end position of the arc.

Parameters [in] pCircularIntplCommand A pointer to an object of the LengthAndEndCircularIntplCommand class that contains the interpolation parameters. [in] pTrigger A pointer to an object of the Trigger class that specifies the trigger
condition.

Remarks

This function moves two axes in a circular arc. The absolute end position of the arc and the arc length are specified. The motion will only begin when the specified trigger condition is satisfied.

See also Length and End , Trigger Motion

## Overload 9

```cpp
WMX3APIFUNC StartCircularIntplPos ( LengthAndEndCircularIntplCommand * pCircularIntplCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_motion.html#ac85934b064c117bf7fbb49e2b6ccac07

Start a triggered circular interpolation motion command with multiple trigger events. The arc is specified by the arc length and the absolute end position of the arc.

Parameters [in] pCircularIntplCommand A pointer to an object of the LengthAndEndCircularIntplCommand class that contains the interpolation parameters. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the
trigger events.

Remarks

This function moves two axes in a circular arc. The absolute end position of the arc and the arc length are specified. The motion will only begin when the specified multi-event trigger condition is satisfied.

See also Length and End , Trigger Events

## Overload 10

```cpp
WMX3APIFUNC StartCircularIntplPos ( RadiusAndEndCircularIntplCommand * pCircularIntplCommand )
```

Source: classwmx3_api_1_1_motion.html#a2f610b517869ce252eb3e5894be8b538

Start a circular interpolation motion command. The arc is specified by the arc radius and the absolute end position of the arc.

Parameters [in] pCircularIntplCommand A pointer to an object of the RadiusAndEndCircularIntplCommand class that contains the interpolation parameters.

Remarks

This function moves two axes in a circular arc. The absolute end position of the arc and the arc radius are specified.

See also Radius and End

## Overload 11

```cpp
WMX3APIFUNC StartCircularIntplPos ( RadiusAndEndCircularIntplCommand * pCircularIntplCommand , Trigger * pTrigger )
```

Source: classwmx3_api_1_1_motion.html#a574033412c6739207c00758986baf9ad

Start a triggered circular interpolation motion command. The arc is specified by the arc radius and the absolute end position of the arc.

Parameters [in] pCircularIntplCommand A pointer to an object of the RadiusAndEndCircularIntplCommand class that contains the interpolation parameters. [in] pTrigger A pointer to an object of the Trigger class that specifies the trigger
condition.

Remarks

This function moves two axes in a circular arc. The absolute end position of the arc and the arc radius are specified. The motion will only begin when the specified trigger condition is satisfied.

See also Radius and End , Trigger Motion

## Overload 12

```cpp
WMX3APIFUNC StartCircularIntplPos ( RadiusAndEndCircularIntplCommand * pCircularIntplCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_motion.html#a3eee3d40980ff49eec8fc41e0d7229ba

Start a triggered circular interpolation motion command with multiple trigger events. The arc is specified by the arc radius and the absolute end position of the arc.

Parameters [in] pCircularIntplCommand A pointer to an object of the RadiusAndEndCircularIntplCommand class that contains the interpolation parameters. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the
trigger events.

Remarks

This function moves two axes in a circular arc. The absolute end position of the arc and the arc radius are specified. The motion will only begin when the specified multi-event trigger condition is satisfied.

See also Radius and End , Trigger Events

## Overload 13

```cpp
WMX3APIFUNC StartCircularIntplPos ( ThroughAndEnd3DCircularIntplCommand * pCircularIntplCommand )
```

Source: classwmx3_api_1_1_motion.html#a04701100634de2db844abbeb6ded5119

Start a three-dimensional circular interpolation motion command. The arc is specified by an absolute through point on the arc that the axes pass through during the interpolation, and the absolute end position of the arc.

Parameters [in] pCircularIntplCommand A pointer to an object of the ThroughAndEnd3DCircularIntplCommand class that contains the interpolation parameters.

Remarks

This function moves three axes in a circular arc in three dimensional space. An absolute through position (a position on the arc that the axes pass through) and the absolute end position of the arc are specified.

See also 3D Through and End

## Overload 14

```cpp
WMX3APIFUNC StartCircularIntplPos ( ThroughAndEnd3DCircularIntplCommand * pCircularIntplCommand , Trigger * pTrigger )
```

Source: classwmx3_api_1_1_motion.html#a2b2c151297d5f93b00c2aff7375b997d

Start a triggered three-dimensional circular interpolation motion command. The arc is specified by an absolute through point on the arc that the axes pass through during the interpolation, and the absolute end position of the arc.

Parameters [in] pCircularIntplCommand A pointer to an object of the ThroughAndEnd3DCircularIntplCommand class that contains the interpolation parameters. [in] pTrigger A pointer to an object of the Trigger class that specifies the trigger
condition.

Remarks

This function moves three axes in a circular arc in three dimensional space. An absolute through position (a position on the arc that the axes pass through) and the absolute end position of the arc are specified. The motion will only begin
when the specified trigger condition is satisfied.

See also 3D Through and End , Trigger Motion

## Overload 15

```cpp
WMX3APIFUNC StartCircularIntplPos ( ThroughAndEnd3DCircularIntplCommand * pCircularIntplCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_motion.html#aae5dcaa2f0f78033d5e4ab7c74506d54

Start a three-dimensional triggered circular interpolation motion command with multiple trigger events. The arc is specified by an absolute through point on the arc that the axes pass through during the interpolation, and the absolute end
position of the arc.

Parameters [in] pCircularIntplCommand A pointer to an object of the ThroughAndEnd3DCircularIntplCommand class that contains the interpolation parameters. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains
the trigger events.

Remarks

This function moves three axes in a circular arc in three dimensional space. An absolute through position (a position on the arc that the axes pass through) and the absolute end position of the arc are specified. The motion will only begin
when the specified multi-event trigger condition is satisfied.

See also 3D Through and End , Trigger Events

## Overload 16

```cpp
WMX3APIFUNC StartCircularIntplPos ( ThroughAndEndCircularIntplCommand * pCircularIntplCommand )
```

Source: classwmx3_api_1_1_motion.html#a88df2a2a367da0ed1a2b875fa61308b6

Start a circular interpolation motion command. The arc is specified by an absolute through point on the arc that the axes pass through during the interpolation, and the absolute end position of the arc.

Parameters [in] pCircularIntplCommand A pointer to an object of the ThroughAndEndCircularIntplCommand class that contains the interpolation parameters.

Remarks

This function moves two axes in a circular arc. An absolute through position (a position on the arc that the axes pass through) and the absolute end position of the arc are specified.

See also Through and End

## Overload 17

```cpp
WMX3APIFUNC StartCircularIntplPos ( ThroughAndEndCircularIntplCommand * pCircularIntplCommand , Trigger * pTrigger )
```

Source: classwmx3_api_1_1_motion.html#aadd7a9ee20f13dab85cf13a8abb17d2e

Start a triggered circular interpolation motion command. The arc is specified by an absolute through point on the arc that the axes pass through during the interpolation, and the absolute end position of the arc.

Parameters [in] pCircularIntplCommand A pointer to an object of the ThroughAndEndCircularIntplCommand class that contains the interpolation parameters. [in] pTrigger A pointer to an object of the Trigger class that specifies the trigger
condition.

Remarks

This function moves two axes in a circular arc. An absolute through position (a position on the arc that the axes pass through) and the absolute end position of the arc are specified. The motion will only begin when the specified trigger
condition is satisfied.

See also Through and End , Trigger Motion

## Overload 18

```cpp
WMX3APIFUNC StartCircularIntplPos ( ThroughAndEndCircularIntplCommand * pCircularIntplCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_motion.html#a29cd5c531d67a7244b32688502994785

Start a triggered circular interpolation motion command with multiple trigger events. The arc is specified by an absolute through point on the arc that the axes pass through during the interpolation, and the absolute end position of the
arc.

Parameters [in] pCircularIntplCommand A pointer to an object of the ThroughAndEndCircularIntplCommand class that contains the interpolation parameters. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the
trigger events.

Remarks

This function moves two axes in a circular arc. An absolute through position (a position on the arc that the axes pass through) and the absolute end position of the arc are specified. The motion will only begin when the specified
multi-event trigger condition is satisfied.

See also Through and End , Trigger Events
