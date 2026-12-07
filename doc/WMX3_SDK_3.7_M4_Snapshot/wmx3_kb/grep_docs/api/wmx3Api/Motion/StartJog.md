# wmx3Api::Motion::StartJog

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::StartJog
- StartJog
- wmx3Api::Motion
- WMX3APIFUNC StartJog(JogCommand *pJogCommand);
- Motion
- WMX3APIFUNC StartJog(TimedJogCommand *pTimedJogCommand);
- WMX3APIFUNC StartJog(unsigned int numCommands, JogCommand *pJogCommand);
- WMX3APIFUNC StartJog(unsigned int numCommands, TimedJogCommand *pTimedJogCommand);

## Signatures

```cpp
WMX3APIFUNC StartJog ( JogCommand * pJogCommand )
```

```cpp
WMX3APIFUNC StartJog ( TimedJogCommand * pTimedJogCommand )
```

```cpp
WMX3APIFUNC StartJog ( TriggerJogCommand * pJogCommand )
```

```cpp
WMX3APIFUNC StartJog ( TriggerTimedJogCommand * pTimedJogCommand )
```

```cpp
WMX3APIFUNC StartJog ( JogCommand * pJogCommand , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartJog ( TimedJogCommand * pTimedJogCommand , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartJog ( unsigned int numCommands , JogCommand * pJogCommand )
```

```cpp
WMX3APIFUNC StartJog ( unsigned int numCommands , TimedJogCommand * pTimedJogCommand )
```

```cpp
WMX3APIFUNC StartJog ( unsigned int numCommands , TriggerJogCommand * pJogCommand )
```

```cpp
WMX3APIFUNC StartJog ( unsigned int numCommands , TriggerTimedJogCommand * pTimedJogCommand )
```

```cpp
WMX3APIFUNC StartJog ( unsigned int numCommands , JogCommand * pJogCommand , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartJog ( unsigned int numCommands , TimedJogCommand * pTimedJogCommand , TriggerEvents * pTriggerEvents )
```

## Overload 1

```cpp
WMX3APIFUNC StartJog ( JogCommand * pJogCommand )
```

Source: classwmx3_api_1_1_motion.html#a2fa6e0215067395c3f75560c74319131

Start a jog command.

Parameters [in] pJogCommand A pointer to an object of the JogCommand class that contains the jog command parameters.

Remarks

This function will command the specified axis to accelerate to the specified velocity, and then continue moving at the specified velocity until stopped. The specified velocity may be positive or negative. The axis will move in the reverse
direction if the velocity is negative.

Position commands executed by StartPos (and equivalent events) can be overridden by jog commands. Jog commands can also be overridden by StartPos (and equivalent events). However, an axis that is executing trigger motion cannot be
overridden by jog commands until after the trigger condition has been satisfied. Similarly, an axis that is paused with the Pause function cannot be overridden by jog commands until after it is resumed with the Resume function.

## Overload 2

```cpp
WMX3APIFUNC StartJog ( JogCommand * pJogCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_motion.html#adf9f1ae0e41289604b7463d00677d57d

Start a triggered jog command with multiple trigger events.

Parameters [in] pJogCommand A pointer to an object of the JogCommand class that contains the jog command parameters. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events.

Remarks

This function will command the specified axis to accelerate to the specified velocity, and then continue moving at the specified velocity until stopped. The specified velocity may be positive or negative. The axis will move in the reverse
direction if the velocity is negative.

Position commands executed by StartPos (and equivalent events) can be overridden by jog commands. Jog commands can also be overridden by StartPos (and equivalent events). However, an axis that is executing trigger motion cannot be
overridden by jog commands until after the trigger condition has been satisfied. Similarly, an axis that is paused with the Pause function cannot be overridden by jog commands until after it is resumed with the Resume function.

The motion will begin when the specified multi-event trigger condition is satisfied.

See also Trigger Events

## Overload 3

```cpp
WMX3APIFUNC StartJog ( TimedJogCommand * pTimedJogCommand )
```

Source: classwmx3_api_1_1_motion.html#a1eee21b0bf269c5e4cf7689c75c46fdc

Start a timed jog command.

Parameters [in] pTimedJogCommand A pointer to an object of the TimedJogCommand class that contains the timed jog command parameters.

Remarks

This function will command the axis to accelerate to the profile velocity in the time specified in the profile accTimeMilliseconds , run for the runTimeMilliseconds amount of time, and then decelerate to rest in the time specified in the
profile decTimeMilliseconds . The total time that the axis is in motion is the sum of accTimeMilliseconds , runTimeMilliseconds , and decTimeMilliseconds .

While accelerating, or while jogging at the specified velocity, the axis will be in the Jog operation mode. While decelerating, the axis will be in the Stop operation mode.

The timer used by this function is a real time timer and not a Windows-level timer. Because of this, the specified times are followed precisely, and the total distance traveled will be exactly the same each time this function is called if
the parameters are kept identical.

Like StartJog , the commanded axis can be stopped before the entire motion finishes using functions such as Stop .

Only the following ProfileType s are supported by this function. Specifying any other ProfileType will cause this function to return an error.

TimeAccTrapezoidal TimeAccSCurve TimeAccJerkRatio TimeAccParabolic TimeAccSin TimeAccAdvancedS

## Overload 4

```cpp
WMX3APIFUNC StartJog ( TimedJogCommand * pTimedJogCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_motion.html#af26dbf043bc6620cca08b9349b1d737d

Start a triggered timed jog command with multiple trigger events.

Parameters [in] pTimedJogCommand A pointer to an object of the TimedJogCommand class that contains the timed jog command parameters. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events.

Remarks

This function will command the axis to accelerate to the profile velocity in the time specified in the profile accTimeMilliseconds , run for the runTimeMilliseconds amount of time, and then decelerate to rest in the time specified in the
profile decTimeMilliseconds . The total time that the axis is in motion is the sum of accTimeMilliseconds , runTimeMilliseconds , and decTimeMilliseconds .

While accelerating, or while jogging at the specified velocity, the axis will be in the Jog operation mode. While decelerating, the axis will be in the Stop operation mode.

The timer used by this function is a real time timer and not a Windows-level timer. Because of this, the specified times are followed precisely, and the total distance traveled will be exactly the same each time this function is called if
the parameters are kept identical.

Like StartJog , the commanded axis can be stopped before the entire motion finishes using functions such as Stop .

Only the following ProfileType s are supported by this function. Specifying any other ProfileType will cause this function to return an error.

TimeAccTrapezoidal TimeAccSCurve TimeAccJerkRatio TimeAccParabolic TimeAccSin TimeAccAdvancedS

The motion will begin when the specified multi-event trigger condition is satisfied.

See also Trigger Events

## Overload 5

```cpp
WMX3APIFUNC StartJog ( TriggerJogCommand * pJogCommand )
```

Source: classwmx3_api_1_1_motion.html#a2c64d9fed2d33bf2455f43920caedc9e

Start a triggered jog command.

Parameters [in] pJogCommand A pointer to an object of the TriggerJogCommand class that contains the triggered jog command parameters.

Remarks

This function will command the specified axis to accelerate to the specified velocity, and then continue moving at the specified velocity until stopped. The specified velocity may be positive or negative. The axis will move in the reverse
direction if the velocity is negative.

Position commands executed by StartPos (and equivalent events) can be overridden by jog commands. Jog commands can also be overridden by StartPos (and equivalent events). However, an axis that is executing trigger motion cannot be
overridden by jog commands until after the trigger condition has been satisfied. Similarly, an axis that is paused with the Pause function cannot be overridden by jog commands until after it is resumed with the Resume function.

The motion will begin when the specified trigger condition is satisfied.

See also Trigger Motion

## Overload 6

```cpp
WMX3APIFUNC StartJog ( TriggerTimedJogCommand * pTimedJogCommand )
```

Source: classwmx3_api_1_1_motion.html#a91eb8cc4b9a3c1c72f533893da783871

Start a triggered timed jog command.

Parameters [in] pTimedJogCommand A pointer to an object of the TriggerTimedJogCommand class that contains the triggered timed jog command parameters.

Remarks

This function will command the axis to accelerate to the profile velocity in the time specified in the profile accTimeMilliseconds , run for the runTimeMilliseconds amount of time, and then decelerate to rest in the time specified in the
profile decTimeMilliseconds . The total time that the axis is in motion is the sum of accTimeMilliseconds , runTimeMilliseconds , and decTimeMilliseconds .

While accelerating, or while jogging at the specified velocity, the axis will be in the Jog operation mode. While decelerating, the axis will be in the Stop operation mode.

The timer used by this function is a real time timer and not a Windows-level timer. Because of this, the specified times are followed precisely, and the total distance traveled will be exactly the same each time this function is called if
the parameters are kept identical.

Like StartJog , the commanded axis can be stopped before the entire motion finishes using functions such as Stop .

Only the following ProfileType s are supported by this function. Specifying any other ProfileType will cause this function to return an error.

TimeAccTrapezoidal TimeAccSCurve TimeAccJerkRatio TimeAccParabolic TimeAccSin TimeAccAdvancedS

The motion will begin when the specified trigger condition is satisfied.

See also Trigger Motion

## Overload 7

```cpp
WMX3APIFUNC StartJog ( unsigned int numCommands , JogCommand * pJogCommand )
```

Source: classwmx3_api_1_1_motion.html#a6431475620ea8834c04cab7c008017a1

Start jog commands for multiple axes.

Parameters [in] numCommands The number of jog commands. Each command controls a single axis. [in] pJogCommand A pointer to an array of objects of the JogCommand class that contain the parameters of the jog commands. The number of elements
in the array must equal numCommands.

Remarks

This command executes the StartJog function for multiple axes.

## Overload 8

```cpp
WMX3APIFUNC StartJog ( unsigned int numCommands , JogCommand * pJogCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_motion.html#a57f5d5194a8f9fb2692111d19be782b7

Start triggered jog commands with multiple trigger events for multiple axes.

Parameters [in] numCommands The number of jog commands. Each command controls a single axis. [in] pJogCommand A pointer to an array of objects of the JogCommand class that contain the parameters of the jog commands. The number of elements
in the array must equal numCommands. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events. All commanded axes share the same trigger events. This parameter should not be an array.

Remarks

This command executes the StartJog function for multiple axes.

The motion will begin for all axes when the specified multi-event trigger condition is satisfied.

See also Trigger Events

## Overload 9

```cpp
WMX3APIFUNC StartJog ( unsigned int numCommands , TimedJogCommand * pTimedJogCommand )
```

Source: classwmx3_api_1_1_motion.html#aaeb8cc5f116d2bbe83d344f9efd6c5ca

Start timed jog commands for multiple axes.

Parameters [in] numCommands The number of timed jog commands. Each command controls a single axis. [in] pTimedJogCommand A pointer to an array of objects of the TimedJogCommand class that contain the parameters of the jog commands. The
number of elements in the array must equal numCommands.

Remarks

This command executes the StartJog function for multiple axes.

## Overload 10

```cpp
WMX3APIFUNC StartJog ( unsigned int numCommands , TimedJogCommand * pTimedJogCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_motion.html#a0106ef4cd216e7a51d664199d28a75e3

Start triggered timed jog commands with multiple trigger events for multiple axes.

Parameters [in] numCommands The number of jog commands. Each command controls a single axis. [in] pTimedJogCommand A pointer to an array of objects of the TimedJogCommand class that contain the parameters of the timed jog commands. The
number of elements in the array must equal numCommands. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events. All commanded axes share the same trigger events. This parameter should not be
an array.

Remarks

This command executes the StartJog function for multiple axes.

The motion will begin for all axes when the specified multi-event trigger condition is satisfied.

See also Trigger Events

## Overload 11

```cpp
WMX3APIFUNC StartJog ( unsigned int numCommands , TriggerJogCommand * pJogCommand )
```

Source: classwmx3_api_1_1_motion.html#a9cdab94d9efd0a1f2f602c4e92c5757f

Start triggered jog commands for multiple axes.

Parameters [in] numCommands The number of triggered jog commands. Each command controls a single axis. [in] pJogCommand A pointer to an array of objects of the TriggerJogCommand class that contain the parameters of the triggered jog
commands. The number of elements in the array must equal numCommands.

Remarks

This command executes the StartJog function for multiple axes.

The motion will begin for each axis when the specified trigger condition for that axis is satisfied.

See also Trigger Motion

## Overload 12

```cpp
WMX3APIFUNC StartJog ( unsigned int numCommands , TriggerTimedJogCommand * pTimedJogCommand )
```

Source: classwmx3_api_1_1_motion.html#a19543c1f193602796601b8bc1d660cc9

Start triggered timed jog commands for multiple axes.

Parameters [in] numCommands The number of triggered timed jog commands. Each command controls a single axis. [in] pTimedJogCommand A pointer to an array of objects of the TriggerTimedJogCommand class that contain the parameters of the
triggered jog commands. The number of elements in the array must equal numCommands.

Remarks

This command executes the StartJog function for multiple axes.

The motion will begin for each axis when the specified trigger condition for that axis is satisfied.

See also Trigger Motion
