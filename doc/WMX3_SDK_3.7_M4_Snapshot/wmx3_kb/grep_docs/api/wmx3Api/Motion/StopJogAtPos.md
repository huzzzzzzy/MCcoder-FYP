# wmx3Api::Motion::StopJogAtPos

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::StopJogAtPos
- StopJogAtPos
- wmx3Api::Motion
- WMX3APIFUNC StopJogAtPos(PosCommand *pPosCommand);
- Motion
- WMX3APIFUNC StopJogAtPos(unsigned int numCommands, PosCommand *pPosCommand);

## Signatures

```cpp
WMX3APIFUNC StopJogAtPos ( PosCommand * pPosCommand )
```

```cpp
WMX3APIFUNC StopJogAtPos ( unsigned int numCommands , PosCommand * pPosCommand )
```

## Overload 1

```cpp
WMX3APIFUNC StopJogAtPos ( PosCommand * pPosCommand )
```

Source: classwmx3_api_1_1_motion.html#a694842e701c8f060d2ae45df53ef283c

Stop an axis executing a jog command at a timing that will cause the axis to stop at exactly the specified position.

Parameters [in] pPosCommand A pointer to a PosCommand that contains the stop jog at pos motion command parameters.

Remarks

This function operates on an axis currently executing a jog command. The axis will smoothly transition from executing a jog command to executing a stop command. The final position of the axis after stopping will be at the specified target
position.

When this function commands a single turn axis and the target position is between 0 and the single turn encoder count, then the axis will continue rotating in the current direction of rotation and start stopping at the position at which the
axis would finish movement at the target position given the specified profile parameters.

## Overload 2

```cpp
WMX3APIFUNC StopJogAtPos ( unsigned int numCommands , PosCommand * pPosCommand )
```

Source: classwmx3_api_1_1_motion.html#a4a97583be486bc1039f54efef5c59fa8

Stop multiple axes executing jog commands at timing that wil cause the axes to stop at exactly the specified positions.

Parameters [in] numCommands The number of stop jog at pos motion commands. Each command controls a single axis. [in] pPosCommand A pointer to an array of objects of the PosCommand class that contain the parameters of the coordinated
position commands. The number of objects in the array must be equal to numCommands.

Remarks

This command executes the StopJogAtPos function for multiple axes.
