# wmx3Api::Motion::StartMovToJog

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::StartMovToJog
- StartMovToJog
- wmx3Api::Motion
- WMX3APIFUNC StartMovToJog(PosToJogCommand *pPosToJogCommand);
- Motion
- WMX3APIFUNC StartMovToJog(unsigned int numCommands, PosToJogCommand *pPosToJogCommand);

## Signatures

```cpp
WMX3APIFUNC StartMovToJog ( PosToJogCommand * pPosToJogCommand )
```

```cpp
WMX3APIFUNC StartMovToJog ( unsigned int numCommands , PosToJogCommand * pPosToJogCommand )
```

## Overload 1

```cpp
WMX3APIFUNC StartMovToJog ( PosToJogCommand * pPosToJogCommand )
```

Source: classwmx3_api_1_1_motion.html#acd367df9df86b8521e069e1d3cffe95b

Start a relative position command and a triggered jog command simultaneously. The position command will be overridden by the jog command when the trigger condition is satisfied.

Parameters [in] pPosToJogCommand A pointer to an object of the PosToJogCommand class that contains the parameters of the position and jog commands.

Remarks

This function is similar to StartPosToJog , except the target position of the position command is specified as a relative position instead of an absolute position.

This function can be used to move the axis by a particular distance, and then keep the axis moving at a constant velocity after moving that distance. To do so, set the trigger condition to be satisfied when the position command completes
(such as TriggerType::RemainingTime with the trigger axis set to the commanded axis and the trigger value set to 0), and set the end velocity of the position command equal to the velocity of the jog command.

## Overload 2

```cpp
WMX3APIFUNC StartMovToJog ( unsigned int numCommands , PosToJogCommand * pPosToJogCommand )
```

Source: classwmx3_api_1_1_motion.html#a66ff6bf4a67012a138bb4f7d8266d746

Start a relative position command and a triggered jog command simulataneously for multiple axes. The position command will be overridden by the jog command when the trigger condition is satisfied.

Parameters [in] numCommands The number of position and jog commands. Each command controls a single axis. [in] pPosToJogCommand A pointer to an array of objects of the PosToJogCommand class that contain the parameters of the motion
commands. The number of objects in the array must be equal to numCommands.

Remarks

This function executes the StartMovToJog function for multiple axes.
