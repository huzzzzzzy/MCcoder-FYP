# wmx3Api::Motion::OverrideVel

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::OverrideVel
- OverrideVel
- wmx3Api::Motion
- WMX3APIFUNC OverrideVel(PosCommand *pPosCommand);
- Motion
- WMX3APIFUNC OverrideVel(unsigned int numCommands, PosCommand *pPosCommand);

## Signatures

```cpp
WMX3APIFUNC OverrideVel ( PosCommand * pPosCommand )
```

```cpp
WMX3APIFUNC OverrideVel ( unsigned int numCommands , PosCommand * pPosCommand )
```

## Overload 1

```cpp
WMX3APIFUNC OverrideVel ( PosCommand * pPosCommand )
```

Source: classwmx3_api_1_1_motion.html#ab61b212082766ad60a17815e5f9dbbc5

Override the velocity of an axis currently executing a position, jog, or velocity command.

Parameters [in] pPosCommand A pointer to an object of the PosCommand class that contains the override velocity. Parameters other than axis and velocity in profile are ignored.

Remarks

This function overrides the target velocity of an axis that is executing one of the following position, jog, or velocity commands:

StartPos / StartMov Pause (when pausing a StartPos / StartMov command) StartJog StartVel

For jog and velocity commands, the target velocity may be a negative value.

The profile of the command will remain unchanged, except the starting velocity of the profile will be ignored and the override will be executed from the current velocity.

## Overload 2

```cpp
WMX3APIFUNC OverrideVel ( unsigned int numCommands , PosCommand * pPosCommand )
```

Source: classwmx3_api_1_1_motion.html#a3b4504533b04ac5829c6c84181669347

Override the velocities of multiple axes currently executing position, jog, or velocity commands.

Parameters [in] numCommands The number of overrides. Each override commands a single axis. [in] pPosCommand A pointer to an array of objects of the PosCommand class that contain the parameters of the override. The number of objects in the
array must be equal to numCommands.

Remarks

This command executes the OverrideVel function for multiple axes.

This function returns an error if any of the commanded axes cannot execute the override. An error is returned if any of the commanded axes are in Idle state.
