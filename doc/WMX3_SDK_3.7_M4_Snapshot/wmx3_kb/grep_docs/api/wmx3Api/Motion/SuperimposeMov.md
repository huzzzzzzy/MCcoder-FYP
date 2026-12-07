# wmx3Api::Motion::SuperimposeMov

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::SuperimposeMov
- SuperimposeMov
- wmx3Api::Motion
- WMX3APIFUNC SuperimposeMov(PosCommand *pPosCommand);
- Motion
- WMX3APIFUNC SuperimposeMov(unsigned int numCommands, PosCommand *pPosCommand);

## Signatures

```cpp
WMX3APIFUNC SuperimposeMov ( PosCommand * pPosCommand )
```

```cpp
WMX3APIFUNC SuperimposeMov ( unsigned int numCommands , PosCommand * pPosCommand )
```

## Overload 1

```cpp
WMX3APIFUNC SuperimposeMov ( PosCommand * pPosCommand )
```

Source: classwmx3_api_1_1_motion.html#a91bbd91d37236545a36a05da16538b65

Start a relative position superimposed motion command. The superimposed motion command will execute on top of any other motion that the axis may already be executing.

Parameters [in] pPosCommand A pointer to an object of the PosCommand class that contains the parameters of the superimposed motion command.

Remarks

This function moves the specified axis by the specified distance on top of any other motion that the axis may already be executing. During the superimposed motion, the velocity of the axis will equal the sum of the velocities of the two
motions. The superimposed motion will have an acceleration segment and a deceleration segment, which may or may not coincide with the acceleration and deceleration segments of the motion the axis was executing. Depending on the profile
parameters and the type of motion that the axis is already executing, the superimposed motion may complete before or after the motion that the axis is already executing.

The motion caused by this command does not affect the axis OperationState . For example, if this function is called while the axis is Idle , the axis will move, but remain in the idle operation state. To check whether an axis is executing
superimposed motion, see the Exec Superimposed Motion status.

The motion caused by this command cannot be stopped using normal Stop functions. To stop superimposed motion, use the StopSuperimpose function.

This function currently supports superimposing axes in Idle , Pos , or Jog operation states. If this function is called for axes in other operation states, an error will be returned.

## Overload 2

```cpp
WMX3APIFUNC SuperimposeMov ( unsigned int numCommands , PosCommand * pPosCommand )
```

Source: classwmx3_api_1_1_motion.html#ae1a6c2e030f71a171ab1b9dd7e173715

Start superimposed relative position commands for multiple axes. The superimposed motion commands will execute on top of any other motion that the axes may already be executing.

Parameters [in] numCommands The number of superimposed motion commands. Each command controls a single axis. [in] pPosCommand A pointer to an array of objects of the PosCommand class that contain the parameters of the superimposed motion
commands.

Remarks

This command executes the SuperimposeMov function for multiple axes.

This function currently supports superimposing axes in Idle , Pos , or Jog operation states. If this function is called for axes in other operation states, an error will be returned.
