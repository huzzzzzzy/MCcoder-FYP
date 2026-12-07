# wmx3Api::Velocity::StartTrqToVel

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Velocity
Manual version: 3.6u1

Aliases:
- wmx3Api::Velocity::StartTrqToVel
- StartTrqToVel
- wmx3Api::Velocity
- WMX3APIFUNC StartTrqToVel(TriggerVelCommand *pTriggerVelCommand);
- Velocity
- WMX3APIFUNC StartTrqToVel(unsigned int numCommands, TriggerVelCommand *pTriggerVelCommand);
- WMX3APIFUNC StartTrqToVel(VelCommand *pVelCommand, TriggerEvents *pTriggerEvents);
- WMX3APIFUNC StartTrqToVel(unsigned int numCommands, VelCommand *pVelCommand, TriggerEvents *pTriggerEvents);

## Signatures

```cpp
WMX3APIFUNC StartTrqToVel ( TriggerVelCommand * pTriggerVelCommand )
```

```cpp
WMX3APIFUNC StartTrqToVel ( unsigned int numCommands , TriggerVelCommand * pTriggerVelCommand )
```

```cpp
WMX3APIFUNC StartTrqToVel ( VelCommand * pVelCommand , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartTrqToVel ( unsigned int numCommands , VelCommand * pVelCommand , TriggerEvents * pTriggerEvents )
```

## Overload 1

```cpp
WMX3APIFUNC StartTrqToVel ( TriggerVelCommand * pTriggerVelCommand )
```

Source: classwmx3_api_1_1_velocity.html#a14a3783af9d11952346a49cdd7d0c769

Start a triggered velocity command for an axis that is currently executing a torque command.

Parameters [in] pTriggerVelCommand A pointer to an object of the TriggerVelCommand class that contains the velocity command parameters.

Remarks

This function will override a torque command with a velocity command when the trigger condition is satisfied. The axis command mode will automatically change from Torque mode to Velocity mode.

Like the StartVel function, the acceleration and deceleration (or acceleration time and deceleration time for certain profile types) can be set to 0 for infinite acceleration and deceleration.

This function does not support the SameTimeCompletion , StaggeredTimeCompletion , and StaggeredDistanceCompletion trigger types. Specifying these trigger types will cause the TriggerTypeNotSupported error to be returned.

See also Command Mode

## Overload 2

```cpp
WMX3APIFUNC StartTrqToVel ( VelCommand * pVelCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_velocity.html#af0fae487a8407ee01879873e9ab4d486

Start a triggered velocity command for an axis that is currently executing a torque command. The trigger condition can have multiple trigger events.

Parameters [in] pVelCommand A pointer to an object of the VelCommand class that contains the parameters of the velocity command. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events.

Remarks

This function will override a torque command with a velocity command when the multiple event trigger condition is satisfied. The axis command mode will automatically change from Torque mode to Velocity mode.

Like the StartVel function, the acceleration and deceleration (or acceleration time and deceleration time for certain profile types) can be set to 0 for infinite acceleration and deceleration.

This function does not support the SameTimeCompletion , StaggeredTimeCompletion , and StaggeredDistanceCompletion trigger types. Specifying these trigger types will cause the TriggerTypeNotSupported error to be returned.

See also Command Mode

## Overload 3

```cpp
WMX3APIFUNC StartTrqToVel ( unsigned int numCommands , TriggerVelCommand * pTriggerVelCommand )
```

Source: classwmx3_api_1_1_velocity.html#a06e1b643e2deab9de081e798ac1bec0c

Start triggered velocity commands for multiple axes that are currently executing torque commands.

Parameters [in] numCommands The number of velocity commands. Each command controls a single axis. [in] pTriggerVelCommand A pointer to an array of objects of the TriggerVelCommand class that contain the parameters of the velocity commands.
The number of elements in the array must equal numCommands.

Remarks

This function executes the StartTrqToVel API function for multiple axes.

## Overload 4

```cpp
WMX3APIFUNC StartTrqToVel ( unsigned int numCommands , VelCommand * pVelCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_velocity.html#adb5d0c424dd7039cb7d3271d5d0b8b53

Start triggered velocity commands for multiple axes that are currently executing torque commands. The trigger conditions can have multiple trigger events.

Parameters [in] numCommands The number of velocity commands. Each command controls a single axis. [in] pVelCommand A pointer to an array of objects of the VelCommand class that contain the parameters of the velocity commands. The number of
elements in the array must equal numCommands. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events. This parameter should not be an array.

Remarks

This function executes the StartTrqToVel API function for multiple axes. All commanded axes share the same trigger events.
