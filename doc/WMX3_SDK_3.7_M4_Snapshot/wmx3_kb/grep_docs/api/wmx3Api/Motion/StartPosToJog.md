# wmx3Api::Motion::StartPosToJog

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::StartPosToJog
- StartPosToJog
- wmx3Api::Motion
- WMX3APIFUNC StartPosToJog(TriggerJogCommand *pTriggerJogCommand);
- Motion
- WMX3APIFUNC StartPosToJog(unsigned int numCommands, TriggerJogCommand *pTriggerJogCommand);
- WMX3APIFUNC StartPosToJog(JogCommand *pJogCommand, TriggerEvents *pTriggerEvents);
- WMX3APIFUNC StartPosToJog(unsigned int numCommands, JogCommand *pJogCommand, TriggerEvents *pTriggerEvents);
- WMX3APIFUNC StartPosToJog(PosToJogCommand *pPosToJogCommand);
- WMX3APIFUNC StartPosToJog(unsigned int numCommands, PosToJogCommand *pPosToJogCommand);

## Signatures

```cpp
WMX3APIFUNC StartPosToJog ( TriggerJogCommand * pTriggerJogCommand )
```

```cpp
WMX3APIFUNC StartPosToJog ( unsigned int numCommands , TriggerJogCommand * pTriggerJogCommand )
```

```cpp
WMX3APIFUNC StartPosToJog ( JogCommand * pJogCommand , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartPosToJog ( unsigned int numCommands , JogCommand * pJogCommand , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartPosToJog ( PosToJogCommand * pPosToJogCommand )
```

```cpp
WMX3APIFUNC StartPosToJog ( unsigned int numCommands , PosToJogCommand * pPosToJogCommand )
```

## Overload 1

```cpp
WMX3APIFUNC StartPosToJog ( JogCommand * pJogCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_motion.html#a891cd1244e7b63027d987e9838e04907

Start a triggered jog command for an axis that is currently executing a position command. The trigger condition can have multiple trigger events.

Parameters [in] pJogCommand A pointer to an object of the JogCommand class that contains the parameters of the jog command. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events.

Remarks

This function will override a position command with a jog command when the multiple event trigger condition is satisfied.

Aside from specifying the trigger condition using the TriggerEvents class, the specifications for this function are the same as StartPosToJog .

## Overload 2

```cpp
WMX3APIFUNC StartPosToJog ( PosToJogCommand * pPosToJogCommand )
```

Source: classwmx3_api_1_1_motion.html#ae2dd5e7e0ce69b4f682413180b2e7205

Start an absolute position command and a triggered jog command simultaneously. The position command will be overridden by the jog command when the trigger condition is satisfied.

Parameters [in] pPosToJogCommand A pointer to an object of the PosToJogCommand class that contains the parameters of the position and jog commands.

Remarks

This function starts a position command and a triggered jog command simultaneously for an axis. The position command is executed immediately, and when the trigger condition is satisfied, the position command is overridden by the jog
command.

This function can be used to move the axis to a particular position, and then keep the axis moving at a constant velocity after reaching that position. To do so, set the trigger condition to be satisfied when the position command completes
(such as TriggerType::RemainingTime with the trigger axis set to the commanded axis and the trigger value set to 0), and set the end velocity of the position command equal to the velocity of the jog command.

If this function is executed for an axis that is executing a position command or a jog command, the command will be overridden by the position command specified for this function. For additional information regarding overrides between jog
commands and position commands, see the discussion under StartJog .

Aside from specifying the position command with the jog command, the specifications for this function are the same as StartPosToJog .

## Overload 3

```cpp
WMX3APIFUNC StartPosToJog ( TriggerJogCommand * pTriggerJogCommand )
```

Source: classwmx3_api_1_1_motion.html#a84cda0ce9c4d23425949166130fb17e9

Start a triggered jog command for an axis that is currently executing a position command.

Parameters [in] pTriggerJogCommand A pointer to an object of the PosToJogCommand class that contains the position to jog command parameters.

Remarks

This function will override a position command with a jog command when the trigger condition is satisfied.

This function does not support the SameTimeCompletion , StaggeredTimeCompletion , and StaggeredDistanceCompletion trigger types. Specifying these trigger types will cause the TriggerTypeNotSupported error to be returned.

If the axis is not executing a position command when this function is called, the axis will change to Pos operation state, but will not move until the trigger condition is satisfied. When the trigger condition is satisfied, the jog command
is started.

If the axis finishes the position command it is executing before the trigger condition is satisfied, the axis will remain in Pos operation state until the trigger condition is satisfied and the jog command is started.

If the trigger axis of the trigger condition is set to the same axis as the commanded axis, and the trigger condition is not satisfied at the end of the position command, the jog command will start immediately after the position command
completes (the trigger condition is considered to be satisfied at this time).

## Overload 4

```cpp
WMX3APIFUNC StartPosToJog ( unsigned int numCommands , JogCommand * pJogCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_motion.html#a7c87c371c57aba17c046e9de2d537e42

Start triggered jog commands for multiple axes that are currently executing position commands. The trigger conditions can have multiple trigger events.

Parameters [in] numCommands The number of jog commands. Each command controls a single axis. [in] pJogCommand A pointer to an array of objects of the JogCommand class that contain the parameters of the jog commands. The number of elements
in the array must equal numCommands. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events. This parameter should not be an array.

Remarks

This function executes the StartPosToJog API function for multiple axes. All commanded axes share the same trigger events.

## Overload 5

```cpp
WMX3APIFUNC StartPosToJog ( unsigned int numCommands , PosToJogCommand * pPosToJogCommand )
```

Source: classwmx3_api_1_1_motion.html#afbbfcd23ab78088b27b56a2a8dde25d9

Start an absolute position command and a triggered jog command simulataneously for multiple axes. The position command will be overridden by the jog command when the trigger condition is satisfied.

Parameters [in] numCommands The number of position and jog commands. Each command controls a single axis. [in] pPosToJogCommand A pointer to an array of objects of the PosToJogCommand class that contain the parameters of the motion command.
The number of objects in the array must be equal to numCommands.

Remarks

This function executes the StartPosToJog function for multiple axes.

## Overload 6

```cpp
WMX3APIFUNC StartPosToJog ( unsigned int numCommands , TriggerJogCommand * pTriggerJogCommand )
```

Source: classwmx3_api_1_1_motion.html#ac32325f19a1e1547212d6fd0c0be72e4

Start triggered jog commands for multiple axes that are currently executing position commands.

Parameters [in] numCommands The number of position to jog commands. Each command controls a single axis. [in] pTriggerJogCommand A pointer to an array of objects of the PosToJogCommand class that contain the parameters of the position to
jog commands. The number of elements in the array must equal numCommands.

Remarks

This function executes the StartPosToJog API function for multiple axes.
