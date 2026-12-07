# wmx3Api::Motion::OverrideProfile

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::OverrideProfile
- OverrideProfile
- wmx3Api::Motion
- WMX3APIFUNC OverrideProfile(PosCommand *pPosCommand);
- Motion
- WMX3APIFUNC OverrideProfile(unsigned int numCommands, PosCommand *pPosCommand);

## Signatures

```cpp
WMX3APIFUNC OverrideProfile ( PosCommand * pPosCommand )
```

```cpp
WMX3APIFUNC OverrideProfile ( unsigned int numCommands , PosCommand * pPosCommand )
```

## Overload 1

```cpp
WMX3APIFUNC OverrideProfile ( PosCommand * pPosCommand )
```

Source: classwmx3_api_1_1_motion.html#a7ac0753148aa4425359d7ddc88559811

Override the entire profile of an axis currently executing a position, jog, or velocity command.

Parameters [in] pPosCommand A pointer to an object of the PosCommand class that contains the override profile.

Remarks

This function overrides the entire profile of an axis that is executing one of the following position, jog, or velocity commands:

StartPos / StartMov Pause (when pausing a StartPos / StartMov command) StartJog StartVel

Only the profile is overridden. The target position for axes executing position commands or the target velocity for axes executing jog or velocity commands are not changed.

## Overload 2

```cpp
WMX3APIFUNC OverrideProfile ( unsigned int numCommands , PosCommand * pPosCommand )
```

Source: classwmx3_api_1_1_motion.html#aa10da4bcc56c676a182be0b1cbe88379

Override the entire profiles of multiple axes currently executing position, jog, or velocity commands.

Parameters [in] numCommands The number of overrides. Each override commands a single axis. [in] pPosCommand A pointer to an array of objects of the PosCommand class that contain the parameters of the override. The number of objects in the
array must be equal to numCommands.

Remarks

This command executes the OverrideProfile function for multiple axes.

This function returns an error if any of the commanded axes cannot execute the override. An error is returned if any of the commanded axes are in Idle state.
