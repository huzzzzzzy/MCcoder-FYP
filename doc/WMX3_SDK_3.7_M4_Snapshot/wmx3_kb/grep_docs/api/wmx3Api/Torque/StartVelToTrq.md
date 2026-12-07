# wmx3Api::Torque::StartVelToTrq

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Torque
Manual version: 3.6u1

Aliases:
- wmx3Api::Torque::StartVelToTrq
- StartVelToTrq
- wmx3Api::Torque
- WMX3APIFUNC StartVelToTrq(TriggerTrqCommand *pTriggerTrqCommand);
- Torque
- WMX3APIFUNC StartVelToTrq(unsigned int numCommands, TriggerTrqCommand *pTriggerTrqCommand);
- WMX3APIFUNC StartVelToTrq(TrqCommand *pTrqCommand, TriggerEvents *pTriggerEvents);
- WMX3APIFUNC StartVelToTrq(unsigned int numCommands, TrqCommand *pTrqCommand, TriggerEvents *pTriggerEvents);

## Signatures

```cpp
WMX3APIFUNC StartVelToTrq ( TriggerTrqCommand * pTriggerTrqCommand )
```

```cpp
WMX3APIFUNC StartVelToTrq ( unsigned int numCommands , TriggerTrqCommand * pTriggerTrqCommand )
```

```cpp
WMX3APIFUNC StartVelToTrq ( TrqCommand * pTrqCommand , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartVelToTrq ( unsigned int numCommands , TrqCommand * pTrqCommand , TriggerEvents * pTriggerEvents )
```

## Overload 1

```cpp
WMX3APIFUNC StartVelToTrq ( TriggerTrqCommand * pTriggerTrqCommand )
```

Source: classwmx3_api_1_1_torque.html#ad6c06ade6c14615d960a5f3b92bf71e8

Start a triggered torque command for an axis that is currently executing a velocity command.

Parameters [in] pTriggerTrqCommand A pointer to an object of the TriggerTrqCommand class that contains the torque command parameters.

Remarks

This function will override a velocity command with a torque command when the trigger condition is satisfied. The axis command mode will automatically change from Velocity mode to Torque mode.

The axis commanded by this function must be in the Velocity command mode when this function is called. When the trigger condition is satisfied, the axis will change to Torque mode. The axis will remain in Torque mode even after the torque
command is stopped with the StopTrq function. To return the axis to Velocity mode, use a function to set the axis command mode (such as SetAxisCommandMode ).

The axis commanded by this function must either be in Idle state or be executing a velocity command in the Velocity state. If the axis started in Idle state or the velocity command finishes before the trigger condition is satisfied, the
axis will continue to wait for the trigger condition to become satisfied. When the trigger condition is satisfied, the axis will change to Torque mode and start executing the torque command.

To stop this command before the trigger condition is satisfied, use the Stop function. To stop this command after the trigger condition has been satisfied and the torque command has been executed, use the StopTrq function.

This function does not support the SameTimeCompletion , StaggeredTimeCompletion , and StaggeredDistanceCompletion trigger types. Specifying these trigger types will cause the TriggerTypeNotSupported error to be returned.

See also Command Mode

## Overload 2

```cpp
WMX3APIFUNC StartVelToTrq ( TrqCommand * pTrqCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_torque.html#a889a748d2d743d7d59a7ef9b232632e6

Start a triggered torque command for an axis that is currently executing a velocity command. The trigger condition can have multiple trigger events.

Parameters [in] pTrqCommand A pointer to an object of the TrqCommand class that contains the parameters of the torque command. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events.

Remarks

This function will override a velocity command with a torque command when the multiple event trigger condition is satisfied. The axis command mode will automatically change from Velocity mode to Torque mode.

The axis commanded by this function must be in the Velocity command mode when this function is called. When the trigger condition is satisfied, the axis will change to Torque mode. The axis will remain in Torque mode even after the torque
command is stopped with the StopTrq function. To return the axis to Velocity mode, use a function to set the axis command mode (such as SetAxisCommandMode ).

The axis commanded by this function must either be in Idle state or be executing a velocity command in the Velocity state. If the axis started in Idle state or the velocity command finishes before the trigger condition is satisfied, the
axis will continue to wait for the trigger condition to become satisfied. When the trigger condition is satisfied, the axis will change to Torque mode and start executing the torque command.

To stop this command before the trigger condition is satisfied, use the Stop function. To stop this command after the trigger condition has been satisfied and the torque command has been executed, use the StopTrq function.

This function does not support the SameTimeCompletion , StaggeredTimeCompletion , and StaggeredDistanceCompletion trigger types. Specifying these trigger types will cause the TriggerTypeNotSupported error to be returned.

See also Command Mode

## Overload 3

```cpp
WMX3APIFUNC StartVelToTrq ( unsigned int numCommands , TriggerTrqCommand * pTriggerTrqCommand )
```

Source: classwmx3_api_1_1_torque.html#aea3a6900f42df5aae7f26efde5dbc977

Start triggered torque commands for multiple axes that are currently executing velocity commands.

Parameters [in] numCommands The number of torque commands. Each command controls a single axis. [in] pTriggerTrqCommand A pointer to an array of objects of the TriggerTrqCommand class that contain the parameters of the torque commands. The
number of elements in the array must equal numCommands.

Remarks

This function executes the StartVelToTrq API function for multiple axes.

## Overload 4

```cpp
WMX3APIFUNC StartVelToTrq ( unsigned int numCommands , TrqCommand * pTrqCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_torque.html#af5618003a49e992f71ae1c26f41454c0

Start triggered torque commands for multiple axes that are currently executing velocity commands. The trigger conditions can have multiple trigger events.

Parameters [in] numCommands The number of torque commands. Each command controls a single axis. [in] pTrqCommand A pointer to an array of objects of the TrqCommand class that contain the parameters of the torque commands. The number of
elements in the array must equal numCommands. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events. This parameter should not be an array.

Remarks

This function executes the StartVelToTrq API function for multiple axes. All commanded axes share the same trigger events.
