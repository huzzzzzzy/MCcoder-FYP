# wmx3Api::Torque::StartPosToTrq

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Torque
Manual version: 3.6u1

Aliases:
- wmx3Api::Torque::StartPosToTrq
- StartPosToTrq
- wmx3Api::Torque
- WMX3APIFUNC StartPosToTrq(TriggerTrqCommand *pTriggerTrqCommand);
- Torque
- WMX3APIFUNC StartPosToTrq(unsigned int numCommands, TriggerTrqCommand *pTriggerTrqCommand);
- WMX3APIFUNC StartPosToTrq(TrqCommand *pTrqCommand, TriggerEvents *pTriggerEvents);
- WMX3APIFUNC StartPosToTrq(unsigned int numCommands, TrqCommand *pTrqCommand, TriggerEvents *pTriggerEvents);

## Signatures

```cpp
WMX3APIFUNC StartPosToTrq ( TriggerTrqCommand * pTriggerTrqCommand )
```

```cpp
WMX3APIFUNC StartPosToTrq ( unsigned int numCommands , TriggerTrqCommand * pTriggerTrqCommand )
```

```cpp
WMX3APIFUNC StartPosToTrq ( TrqCommand * pTrqCommand , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartPosToTrq ( unsigned int numCommands , TrqCommand * pTrqCommand , TriggerEvents * pTriggerEvents )
```

## Overload 1

```cpp
WMX3APIFUNC StartPosToTrq ( TriggerTrqCommand * pTriggerTrqCommand )
```

Source: classwmx3_api_1_1_torque.html#a5f8f3192a7285a90573a50880eca57fb

Start a triggered torque command for an axis that is currently executing a position command.

Parameters [in] pTriggerTrqCommand A pointer to an object of the TriggerTrqCommand class that contains the torque command parameters.

Remarks

This function will override a position command with a torque command when the trigger condition is satisfied. The axis command mode will automatically change from Position mode to Torque mode.

The axis commanded by this function must be in the Position command mode when this function is called. When the trigger condition is satisfied, the axis will change to Torque mode. The axis will remain in Torque mode even after the torque
command is stopped with the StopTrq function. To return the axis to Position mode, use a function to set the axis command mode (such as SetAxisCommandMode ).

The axis commanded by this function must either be in Idle state or be executing a position command in the Pos state. If the axis started in Idle state or the position command finishes before the trigger condition is satisfied, the axis
will continue to wait for the trigger condition to become satisfied. When the trigger condition is satisfied, the axis will change to Torque mode and start executing the torque command.

To stop this command before the trigger condition is satisfied, use the Stop function. To stop this command after the trigger condition has been satisfied and the torque command has been executed, use the StopTrq function.

This function does not support the SameTimeCompletion , StaggeredTimeCompletion , and StaggeredDistanceCompletion trigger types. Specifying these trigger types will cause the TriggerTypeNotSupported error to be returned.

See also Command Mode

## Overload 2

```cpp
WMX3APIFUNC StartPosToTrq ( TrqCommand * pTrqCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_torque.html#ad82ab74b3948812b29d761139a69855c

Start a triggered torque command for an axis that is currently executing a position command. The trigger condition can have multiple trigger events.

Parameters [in] pTrqCommand A pointer to an object of the TrqCommand class that contains the parameters of the torque command. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events.

Remarks

This function will override a position command with a torque command when the multiple event trigger condition is satisfied. The axis command mode will automatically change from Position mode to Torque mode.

The axis commanded by this function must be in the Position command mode when this function is called. When the trigger condition is satisfied, the axis will change to Torque mode. The axis will remain in Torque mode even after the torque
command is stopped with the StopTrq function. To return the axis to Position mode, use a function to set the axis command mode (such as SetAxisCommandMode ).

The axis commanded by this function must either be in Idle state or be executing a position command in the Pos state. If the axis started in Idle state or the position command finishes before the trigger condition is satisfied, the axis
will continue to wait for the trigger condition to become satisfied. When the trigger condition is satisfied, the axis will change to Torque mode and start executing the torque command.

To stop this command before the trigger condition is satisfied, use the Stop function. To stop this command after the trigger condition has been satisfied and the torque command has been executed, use the StopTrq function.

This function does not support the SameTimeCompletion , StaggeredTimeCompletion , and StaggeredDistanceCompletion trigger types. Specifying these trigger types will cause the TriggerTypeNotSupported error to be returned.

See also Command Mode

## Overload 3

```cpp
WMX3APIFUNC StartPosToTrq ( unsigned int numCommands , TriggerTrqCommand * pTriggerTrqCommand )
```

Source: classwmx3_api_1_1_torque.html#ac9ea29f19e818796129cf5b8651b3472

Start triggered torque commands for multiple axes that are currently executing position commands.

Parameters [in] numCommands The number of torque commands. Each command controls a single axis. [in] pTriggerTrqCommand A pointer to an array of objects of the TriggerTrqCommand class that contain the parameters of the torque commands. The
number of elements in the array must equal numCommands.

Remarks

This function executes the StartPosToTrq API function for multiple axes.

## Overload 4

```cpp
WMX3APIFUNC StartPosToTrq ( unsigned int numCommands , TrqCommand * pTrqCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_torque.html#ad06d17d0a82d79b2e4e17737158cb28d

Start triggered torque commands for multiple axes that are currently executing position commands. The trigger conditions can have multiple trigger events.

Parameters [in] numCommands The number of torque commands. Each command controls a single axis. [in] pTrqCommand A pointer to an array of objects of the TrqCommand class that contain the parameters of the torque commands. The number of
elements in the array must equal numCommands. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events. This parameter should not be an array.

Remarks

This function executes the StartPosToTrq API function for multiple axes. All commanded axes share the same trigger events.
