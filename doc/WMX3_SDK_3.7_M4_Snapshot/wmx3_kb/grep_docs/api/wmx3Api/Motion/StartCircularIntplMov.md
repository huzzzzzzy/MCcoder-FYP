# wmx3Api::Motion::StartCircularIntplMov

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::StartCircularIntplMov
- StartCircularIntplMov
- wmx3Api::Motion
- WMX3APIFUNC StartCircularIntplMov(CenterAndLengthCircularIntplCommand *pCircularIntplCommand);
- Motion
- WMX3APIFUNC StartCircularIntplMov(CenterAndEndCircularIntplCommand *pCircularIntplCommand);
- WMX3APIFUNC StartCircularIntplMov(ThroughAndEndCircularIntplCommand *pCircularIntplCommand);
- WMX3APIFUNC StartCircularIntplMov(LengthAndEndCircularIntplCommand *pCircularIntplCommand);
- WMX3APIFUNC StartCircularIntplMov(RadiusAndEndCircularIntplCommand *pCircularIntplCommand);
- WMX3APIFUNC StartCircularIntplMov(ThroughAndEnd3DCircularIntplCommand *pCircularIntplCommand);
- WMX3APIFUNC StartCircularIntplMov(CenterAndLengthCircularIntplCommand *pCircularIntplCommand, Trigger *pTrigger);
- WMX3APIFUNC StartCircularIntplMov(CenterAndEndCircularIntplCommand *pCircularIntplCommand, Trigger *pTrigger);
- WMX3APIFUNC StartCircularIntplMov(ThroughAndEndCircularIntplCommand *pCircularIntplCommand, Trigger *pTrigger);
- WMX3APIFUNC StartCircularIntplMov(LengthAndEndCircularIntplCommand *pCircularIntplCommand, Trigger *pTrigger);
- WMX3APIFUNC StartCircularIntplMov(RadiusAndEndCircularIntplCommand *pCircularIntplCommand, Trigger *pTrigger);
- WMX3APIFUNC StartCircularIntplMov(ThroughAndEnd3DCircularIntplCommand *pCircularIntplCommand, Trigger *pTrigger);
- WMX3APIFUNC StartCircularIntplMov(CenterAndLengthCircularIntplCommand *pCircularIntplCommand, TriggerEvents *pTriggerEvents);
- WMX3APIFUNC StartCircularIntplMov(CenterAndEndCircularIntplCommand *pCircularIntplCommand, TriggerEvents *pTriggerEvents);
- WMX3APIFUNC StartCircularIntplMov(ThroughAndEndCircularIntplCommand *pCircularIntplCommand, TriggerEvents *pTriggerEvents);
- WMX3APIFUNC StartCircularIntplMov(LengthAndEndCircularIntplCommand *pCircularIntplCommand, TriggerEvents *pTriggerEvents);
- WMX3APIFUNC StartCircularIntplMov(RadiusAndEndCircularIntplCommand *pCircularIntplCommand, TriggerEvents *pTriggerEvents);
- WMX3APIFUNC StartCircularIntplMov(ThroughAndEnd3DCircularIntplCommand *pCircularIntplCommand, TriggerEvents *pTriggerEvents);

## Signatures

```cpp
WMX3APIFUNC StartCircularIntplMov ( CenterAndLengthCircularIntplCommand * pCircularIntplCommand )
```

```cpp
WMX3APIFUNC StartCircularIntplMov ( CenterAndEndCircularIntplCommand * pCircularIntplCommand )
```

```cpp
WMX3APIFUNC StartCircularIntplMov ( ThroughAndEndCircularIntplCommand * pCircularIntplCommand )
```

```cpp
WMX3APIFUNC StartCircularIntplMov ( LengthAndEndCircularIntplCommand * pCircularIntplCommand )
```

```cpp
WMX3APIFUNC StartCircularIntplMov ( RadiusAndEndCircularIntplCommand * pCircularIntplCommand )
```

```cpp
WMX3APIFUNC StartCircularIntplMov ( ThroughAndEnd3DCircularIntplCommand * pCircularIntplCommand )
```

```cpp
WMX3APIFUNC StartCircularIntplMov ( CenterAndLengthCircularIntplCommand * pCircularIntplCommand , Trigger * pTrigger )
```

```cpp
WMX3APIFUNC StartCircularIntplMov ( CenterAndEndCircularIntplCommand * pCircularIntplCommand , Trigger * pTrigger )
```

```cpp
WMX3APIFUNC StartCircularIntplMov ( ThroughAndEndCircularIntplCommand * pCircularIntplCommand , Trigger * pTrigger )
```

```cpp
WMX3APIFUNC StartCircularIntplMov ( LengthAndEndCircularIntplCommand * pCircularIntplCommand , Trigger * pTrigger )
```

```cpp
WMX3APIFUNC StartCircularIntplMov ( RadiusAndEndCircularIntplCommand * pCircularIntplCommand , Trigger * pTrigger )
```

```cpp
WMX3APIFUNC StartCircularIntplMov ( ThroughAndEnd3DCircularIntplCommand * pCircularIntplCommand , Trigger * pTrigger )
```

```cpp
WMX3APIFUNC StartCircularIntplMov ( CenterAndLengthCircularIntplCommand * pCircularIntplCommand , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartCircularIntplMov ( CenterAndEndCircularIntplCommand * pCircularIntplCommand , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartCircularIntplMov ( ThroughAndEndCircularIntplCommand * pCircularIntplCommand , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartCircularIntplMov ( LengthAndEndCircularIntplCommand * pCircularIntplCommand , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartCircularIntplMov ( RadiusAndEndCircularIntplCommand * pCircularIntplCommand , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartCircularIntplMov ( ThroughAndEnd3DCircularIntplCommand * pCircularIntplCommand , TriggerEvents * pTriggerEvents )
```

## Overload 1

```cpp
WMX3APIFUNC StartCircularIntplMov ( CenterAndEndCircularIntplCommand * pCircularIntplCommand )
```

Source: classwmx3_api_1_1_motion.html#afa523013a31b1ec184b7caf857e08c8b

Start a circular interpolation motion command. The arc is specified by the relative center and end positions of the arc.

Parameters [in] pCircularIntplCommand A pointer to an object of the CenterAndEndCircularIntplCommand class that contains the interpolation parameters.

Remarks

This function moves two axes in a circular arc. The relative center position of the arc (relative to the command positions of the axes at the time that this function is executed) and the relative end position of the arc are specified.

See also Center and End

## Overload 2

```cpp
WMX3APIFUNC StartCircularIntplMov ( CenterAndEndCircularIntplCommand * pCircularIntplCommand , Trigger * pTrigger )
```

Source: classwmx3_api_1_1_motion.html#a562e5d824a0faad48c213e97128446cc

Start a triggered circular interpolation motion command. The arc is specified by the relative center and end positions of the arc.

Parameters [in] pCircularIntplCommand A pointer to an object of the CenterAndEndCircularIntplCommand class that contains the interpolation parameters. [in] pTrigger A pointer to an object of the Trigger class that specifies the trigger
condition.

Remarks

This function moves two axes in a circular arc. The relative center position of the arc (relative to the command positions of the axes at the time that this function is executed) and the relative end position of the arc are specified. The
motion will only begin when the specified trigger condition is satisfied.

See also Center and End , Trigger Motion

## Overload 3

```cpp
WMX3APIFUNC StartCircularIntplMov ( CenterAndEndCircularIntplCommand * pCircularIntplCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_motion.html#ac23ab042578ed4a9038f8ecd2c53e8b6

Start a triggered circular interpolation motion command with multiple trigger events. The arc is specified by the relative center and end positions of the arc.

Parameters [in] pCircularIntplCommand A pointer to an object of the CenterAndEndCircularIntplCommand class that contains the interpolation parameters. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the
trigger events.

Remarks

This function moves two axes in a circular arc. The relative center position of the arc (relative to the command positions of the axes at the time that this function is executed) and the relative end position of the arc are specified. The
motion will only begin when the specified multi-event trigger condition is satisfied.

See also Center and End , Trigger Events

## Overload 4

```cpp
WMX3APIFUNC StartCircularIntplMov ( CenterAndLengthCircularIntplCommand * pCircularIntplCommand )
```

Source: classwmx3_api_1_1_motion.html#a28b74a0090f5be6caaa823df852ffeb8

Start a circular interpolation motion command. The arc is specified by the relative center position of the arc and the arc length.

Parameters [in] pCircularIntplCommand A pointer to an object of the CenterAndLengthCircularIntplCommand class that contains the interpolation parameters.

Remarks

This function moves two axes in a circular arc. The relative center position of the arc (relative to the command positions of the axes at the time that this function is executed) and the arc length are specified.

See also Center and Length

## Overload 5

```cpp
WMX3APIFUNC StartCircularIntplMov ( CenterAndLengthCircularIntplCommand * pCircularIntplCommand , Trigger * pTrigger )
```

Source: classwmx3_api_1_1_motion.html#a27fc5d337e235853c78bd1d0e47dc712

Start a triggered circular interpolation motion command. The arc is specified by the relative center position of the arc and the arc length.

Parameters [in] pCircularIntplCommand A pointer to an object of the CenterAndLengthCircularIntplCommand class that contains the interpolation parameters. [in] pTrigger A pointer to an object of the Trigger class that specifies the trigger
condition.

Remarks

This function moves two axes in a circular arc. The relative center position of the arc (relative to the command positions of the axes at the time that this function is executed) and the arc length are specified. The motion will only begin
when the specified trigger condition is satisfied.

See also Center and Length , Trigger Motion

## Overload 6

```cpp
WMX3APIFUNC StartCircularIntplMov ( CenterAndLengthCircularIntplCommand * pCircularIntplCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_motion.html#a058852a618f63e06a3a70a9403841498

Start a triggered circular interpolation motion command with multiple trigger events. The arc is specified by the relative center position of the arc and the arc length.

Parameters [in] pCircularIntplCommand A pointer to an object of the CenterAndLengthCircularIntplCommand class that contains the interpolation parameters. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains
the trigger events.

Remarks

This function moves two axes in a circular arc. The relative center position of the arc (relative to the command positions of the axes at the time that this function is executed) and the arc length are specified. The motion will only begin
when the specified multi-event trigger condition is satisfied.

See also Center and Length , Trigger Events

## Overload 7

```cpp
WMX3APIFUNC StartCircularIntplMov ( LengthAndEndCircularIntplCommand * pCircularIntplCommand )
```

Source: classwmx3_api_1_1_motion.html#a08c1b336f6a8d13a1a64d1a3f63f813f

Start a circular interpolation motion command. The arc is specified by the arc length and the relative end position of the arc.

Parameters [in] pCircularIntplCommand A pointer to an object of the LengthAndEndCircularIntplCommand class that contains the interpolation parameters.

Remarks

This function moves two axes in a circular arc. The relative end position of the arc (relative to the command positions of the axes at the time that this function is executed) and the arc length are specified.

See also Length and End

## Overload 8

```cpp
WMX3APIFUNC StartCircularIntplMov ( LengthAndEndCircularIntplCommand * pCircularIntplCommand , Trigger * pTrigger )
```

Source: classwmx3_api_1_1_motion.html#ab43f6b4b604ed76782cd14476feec73f

Start a triggered circular interpolation motion command. The arc is specified by the arc length and the relative end position of the arc.

Parameters [in] pCircularIntplCommand A pointer to an object of the LengthAndEndCircularIntplCommand class that contains the interpolation parameters. [in] pTrigger A pointer to an object of the Trigger class that specifies the trigger
condition.

Remarks

This function moves two axes in a circular arc. The relative end position of the arc (relative to the command positions of the axes at the time that this function is executed) and the arc length are specified. The motion will only begin
when the specified trigger condition is satisfied.

See also Length and End , Trigger Motion

## Overload 9

```cpp
WMX3APIFUNC StartCircularIntplMov ( LengthAndEndCircularIntplCommand * pCircularIntplCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_motion.html#a9ff02a3e6e319940b624e7239ab85ffc

Start a triggered circular interpolation motion command with multiple trigger events. The arc is specified by the arc length and the relative end position of the arc.

Parameters [in] pCircularIntplCommand A pointer to an object of the LengthAndEndCircularIntplCommand class that contains the interpolation parameters. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the
trigger events.

Remarks

This function moves two axes in a circular arc. The relative end position of the arc (relative to the command positions of the axes at the time that this function is executed) and the arc length are specified. The motion will only begin
when the specified multi-event trigger condition is satisfied.

See also Length and End , Trigger Events

## Overload 10

```cpp
WMX3APIFUNC StartCircularIntplMov ( RadiusAndEndCircularIntplCommand * pCircularIntplCommand )
```

Source: classwmx3_api_1_1_motion.html#a67e6cc588f084ac72dbd6c9b4c44ec7f

Start a circular interpolation motion command. The arc is specified by the arc radius and the relative end position of the arc.

Parameters [in] pCircularIntplCommand A pointer to an object of the RadiusAndEndCircularIntplCommand class that contains the interpolation parameters.

Remarks

This function moves two axes in a circular arc. The relative end position of the arc (relative to the command positions of the axes at the time that this function is executed) and the arc radius are specified.

See also Radius and End

## Overload 11

```cpp
WMX3APIFUNC StartCircularIntplMov ( RadiusAndEndCircularIntplCommand * pCircularIntplCommand , Trigger * pTrigger )
```

Source: classwmx3_api_1_1_motion.html#af20ce8e97af9f1adb620153d81607e27

Start a triggered circular interpolation motion command. The arc is specified by the arc radius and the relative end position of the arc.

Parameters [in] pCircularIntplCommand A pointer to an object of the RadiusAndEndCircularIntplCommand class that contains the interpolation parameters. [in] pTrigger A pointer to an object of the Trigger class that specifies the trigger
condition.

Remarks

This function moves two axes in a circular arc. The relative end position of the arc (relative to the command positions of the axes at the time that this function is executed) and the arc radius are specified. The motion will only begin
when the specified trigger condition is satisfied.

See also Radius and End , Trigger Motion

## Overload 12

```cpp
WMX3APIFUNC StartCircularIntplMov ( RadiusAndEndCircularIntplCommand * pCircularIntplCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_motion.html#a02a97ae33aff8754a987a173b4b3766b

Start a triggered circular interpolation motion command with multiple trigger events. The arc is specified by the arc radius and the relative end position of the arc.

Parameters [in] pCircularIntplCommand A pointer to an object of the RadiusAndEndCircularIntplCommand class that contains the interpolation parameters. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the
trigger events.

Remarks

This function moves two axes in a circular arc. The relative end position of the arc (relative to the command positions of the axes at the time that this function is executed) and the arc radius are specified. The motion will only begin
when the specified multi-event trigger condition is satisfied.

See also Radius and End , Trigger Events

## Overload 13

```cpp
WMX3APIFUNC StartCircularIntplMov ( ThroughAndEnd3DCircularIntplCommand * pCircularIntplCommand )
```

Source: classwmx3_api_1_1_motion.html#ae50210ae3f93d2210ae707d2dc62d0a9

Start a three-dimensional circular interpolation motion command. The arc is specified by a relative through point on the arc that the axes pass through during the interpolation, and the relative end position of the arc.

Parameters [in] pCircularIntplCommand A pointer to an object of the ThroughAndEnd3DCircularIntplCommand class that contains the interpolation parameters.

Remarks

This function moves three axes in a circular arc in three dimensional space. A relative through position (a position on the arc that the axes pass through) and the relative end position of the arc are specified.

See also 3D Through and End

## Overload 14

```cpp
WMX3APIFUNC StartCircularIntplMov ( ThroughAndEnd3DCircularIntplCommand * pCircularIntplCommand , Trigger * pTrigger )
```

Source: classwmx3_api_1_1_motion.html#af95c6ac7783a2a02b4ca11e9e7d0c8fc

Start a triggered three-dimensional circular interpolation motion command. The arc is specified by a relative through point on the arc that the axes pass through during the interpolation, and the relative end position of the arc.

Parameters [in] pCircularIntplCommand A pointer to an object of the ThroughAndEnd3DCircularIntplCommand class that contains the interpolation parameters. [in] pTrigger A pointer to an object of the Trigger class that specifies the trigger
condition.

Remarks

This function moves three axes in a circular arc in three dimensional space. A relative through position (a position on the arc that the axes pass through) and the relative end position of the arc are specified. The motion will only begin
when the specified trigger condition is satisfied.

See also 3D Through and End , Trigger Motion

## Overload 15

```cpp
WMX3APIFUNC StartCircularIntplMov ( ThroughAndEnd3DCircularIntplCommand * pCircularIntplCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_motion.html#a6f2aac6c86559de8b99eb46ccec6f676

Start a three-dimensional triggered circular interpolation motion command with multiple trigger events. The arc is specified by a relative through point on the arc that the axes pass through during the interpolation, and the relative end
position of the arc.

Parameters [in] pCircularIntplCommand A pointer to an object of the ThroughAndEnd3DCircularIntplCommand class that contains the interpolation parameters. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains
the trigger events.

Remarks

This function moves three axes in a circular arc in three dimensional space. A relative through position (a position on the arc that the axes pass through) and the relative end position of the arc are specified. The motion will only begin
when the specified multi-event trigger condition is satisfied.

See also 3D Through and End , Trigger Events

## Overload 16

```cpp
WMX3APIFUNC StartCircularIntplMov ( ThroughAndEndCircularIntplCommand * pCircularIntplCommand )
```

Source: classwmx3_api_1_1_motion.html#a2f0ff1fb00f699a7bac4fbf024ccc5bf

Start a circular interpolation motion command. The arc is specified by a relative through point on the arc that the axes pass through during the interpolation, and the relative end position of the arc.

Parameters [in] pCircularIntplCommand A pointer to an object of the ThroughAndEndCircularIntplCommand class that contains the interpolation parameters.

Remarks

This function moves two axes in a circular arc. A relative through position (a position on the arc that the axes pass through, relative to the command positions of the axes at the time that this function is executed) and the relative end
position of the arc are specified.

See also Through and End

## Overload 17

```cpp
WMX3APIFUNC StartCircularIntplMov ( ThroughAndEndCircularIntplCommand * pCircularIntplCommand , Trigger * pTrigger )
```

Source: classwmx3_api_1_1_motion.html#a1017c4b18829f8d01e9e1ba5cc6cc00c

Start a triggered circular interpolation motion command. The arc is specified by a relative through point on the arc that the axes pass through during the interpolation, and the relative end position of the arc.

Parameters [in] pCircularIntplCommand A pointer to an object of the ThroughAndEndCircularIntplCommand class that contains the interpolation parameters. [in] pTrigger A pointer to an object of the Trigger class that specifies the trigger
condition.

Remarks

This function moves two axes in a circular arc. A relative through position (a position on the arc that the axes pass through, relative to the command positions of the axes at the time that this function is executed) and the relative end
position of the arc are specified. The motion will only begin when the specified trigger condition is satisfied.

See also Through and End , Trigger Motion

## Overload 18

```cpp
WMX3APIFUNC StartCircularIntplMov ( ThroughAndEndCircularIntplCommand * pCircularIntplCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_motion.html#a2391e4cd4dbc93a616865e631c17df1f

Start a triggered circular interpolation motion command with multiple trigger events. The arc is specified by a relative through point on the arc that the axes pass through during the interpolation, and the relative end position of the arc.

Parameters [in] pCircularIntplCommand A pointer to an object of the ThroughAndEndCircularIntplCommand class that contains the interpolation parameters. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the
trigger events.

Remarks

This function moves two axes in a circular arc. A relative through position (a position on the arc that the axes pass through, relative to the command positions of the axes at the time that this function is executed) and the relative end
position of the arc are specified. The motion will only begin when the specified multi-event trigger condition is satisfied.

See also Through and End , Trigger Events
