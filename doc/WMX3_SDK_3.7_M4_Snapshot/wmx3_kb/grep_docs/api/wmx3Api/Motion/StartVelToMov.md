# wmx3Api::Motion::StartVelToMov

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::StartVelToMov
- StartVelToMov
- wmx3Api::Motion
- Motion
- WMX3APIFUNC StartVelToMov(PosCommand *pPosCommand, TriggerEvents *pTriggerEvents);
- WMX3APIFUNC StartVelToMov(unsigned int numCommands, PosCommand *pPosCommand, TriggerEvents *pTriggerEvents);

## Signatures



```cpp
WMX3APIFUNC StartVelToMov ( PosCommand * pPosCommand , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartVelToMov ( unsigned int numCommands , PosCommand * pPosCommand , TriggerEvents * pTriggerEvents )
```

## Overload 1

```cpp
WMX3APIFUNC StartVelToMov ( PosCommand * pPosCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_motion.html#aec8280fded82dabdfdf2646cccf9c9af

Start a relative triggered position command for an axis that is currently executing a velocity command. The trigger condition can have multiple trigger events.

Parameters [in] pPosCommand A pointer to an object of the PosCommand class that contains the parameters of the position command. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events.

Remarks

This function will override a velocity command with a position command to a relative position when the multiple event trigger condition is satisfied. The target position is relative to the command position of the axis at the time that this
function is executed. The axis command mode will automatically change from Velocity mode to Position mode.

This function does not support the SameTimeCompletion , StaggeredTimeCompletion , and StaggeredDistanceCompletion trigger types. Specifying these trigger types will cause the TriggerTypeNotSupported error to be returned.

See also Command Mode

## Overload 3

```cpp
WMX3APIFUNC StartVelToMov ( unsigned int numCommands , PosCommand * pPosCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_motion.html#ad3e5cf6661a941cf446f53bff4e8e263

Start relative triggered position commands for multiple axes that are currently executing velocity commands. The trigger conditions can have multiple trigger events.

Parameters [in] numCommands The number of position commands. Each command controls a single axis. [in] pPosCommand A pointer to an array of objects of the PosCommand class that contain the parameters of the position commands. The number of
elements in the array must equal numCommands. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events. This parameter should not be an array.

Remarks

This function executes the StartVelToMov API function for multiple axes. All commanded axes share the same trigger events.


## SDK 3.7 项目用法

- [trigger](../../../guide/sdk37-compat/trigger.md)
