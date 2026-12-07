# wmx3Api::Motion::OverridePos

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::OverridePos
- OverridePos
- wmx3Api::Motion
- WMX3APIFUNC OverridePos(PosCommand *pPosCommand);
- Motion
- WMX3APIFUNC OverridePos(unsigned int numCommands, PosCommand *pPosCommand);

## Signatures

```cpp
WMX3APIFUNC OverridePos ( PosCommand * pPosCommand )
```

```cpp
WMX3APIFUNC OverridePos ( unsigned int numCommands , PosCommand * pPosCommand )
```

## Overload 1

```cpp
WMX3APIFUNC OverridePos ( PosCommand * pPosCommand )
```

Source: classwmx3_api_1_1_motion.html#a70354675e0ae10272418fd96bccead14

Override the target position of an axis currently executing a position command. The target position is specified as an absolute position.

Parameters [in] pPosCommand A pointer to an object of the PosCommand class that contains the override position. Parameters other than axis and target are ignored.

Remarks

This function overrides the target position of an axis that is executing one of the following position commands:

StartPos / StartMov Pause (when pausing a StartPos / StartMov command)

The new target position is specified as an absolute position.

The profile of the command will remain unchanged, except the starting velocity of the profile will be ignored and the override will be executed from the current velocity.

## Overload 2

```cpp
WMX3APIFUNC OverridePos ( unsigned int numCommands , PosCommand * pPosCommand )
```

Source: classwmx3_api_1_1_motion.html#a6c7fafd30e84bbbfb9b0aaf7e8f42ad3

Override the target positions of multiple axes currently executing position commands. The target positions are specified as absolute positions.

Parameters [in] numCommands The number of overrides. Each override commands a single axis. [in] pPosCommand A pointer to an array of objects of the PosCommand class that contain the parameters of the override. The number of objects in the
array must be equal to numCommands.

Remarks

This command executes the OverridePos function for multiple axes.

This function returns an error if any of the commanded axes cannot execute the override. An error is returned if any of the commanded axes are in Idle state.
