# wmx3Api::Velocity::OverrideVel

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Velocity
Manual version: 3.6u1

Aliases:
- wmx3Api::Velocity::OverrideVel
- OverrideVel
- wmx3Api::Velocity
- WMX3APIFUNC OverrideVel(VelCommand *pVelCommand);
- Velocity
- WMX3APIFUNC OverrideVel(unsigned int numCommands, VelCommand *pVelCommand);

## Signatures

```cpp
WMX3APIFUNC OverrideVel ( VelCommand * pVelCommand )
```

```cpp
WMX3APIFUNC OverrideVel ( unsigned int numCommands , VelCommand * pVelCommand )
```

## Overload 1

```cpp
WMX3APIFUNC OverrideVel ( VelCommand * pVelCommand )
```

Source: classwmx3_api_1_1_velocity.html#a2954315975656c8d55a32f9d37b649dc

Set an override velocity for a single axis that is currently executing a velocity command.

Parameters [in] pVelCommand A pointer to an object of the VelCommand class that contains the velocity command parameters.

Remarks

This function will override just the velocity of the axis. The axis will retain the profile type, acceleration, deceleration, jerk acceleration, jerk deceleration, and all other motion parameters.

## Overload 2

```cpp
WMX3APIFUNC OverrideVel ( unsigned int numCommands , VelCommand * pVelCommand )
```

Source: classwmx3_api_1_1_velocity.html#a70fe5acb9ae2a29dd47d3e05a73ca47e

Set override velocities for multiple axes that are currently executing velocity commands.

Parameters [in] numCommands The number of velocity commands. Each command controls a single axis. [in] pVelCommand A pointer to an array of objects of the VelCommand class that contain the parameters of the velocity commands. The number of
elements in the array must equal numCommands.

Remarks

This function executes the OverrideVel API function for multiple axes.
