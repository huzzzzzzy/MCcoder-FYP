# wmx3Api::Motion::StartTrqToPos

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::StartTrqToPos
- StartTrqToPos
- wmx3Api::Motion
- Motion
- WMX3APIFUNC StartTrqToPos(PosCommand *pPosCommand, TriggerEvents *pTriggerEvents);
- WMX3APIFUNC StartTrqToPos(unsigned int numCommands, PosCommand *pPosCommand, TriggerEvents *pTriggerEvents);

## Signatures



```cpp
WMX3APIFUNC StartTrqToPos ( PosCommand * pPosCommand , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartTrqToPos ( unsigned int numCommands , PosCommand * pPosCommand , TriggerEvents * pTriggerEvents )
```

## Overload 1

```cpp
WMX3APIFUNC StartTrqToPos ( PosCommand * pPosCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_motion.html#ab0aa1e4b4a5079e1d78cdb3c3a604f45

Start an absolute triggered position command for an axis that is currently executing a torque command. The trigger condition can have multiple trigger events.

Parameters [in] pPosCommand A pointer to an object of the PosCommand class that contains the parameters of the position command. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events.

Remarks

This function will override a torque command with a position command to an absolute position when the multiple event trigger condition is satisfied. The axis command mode will automatically change from Torque mode to Position mode.

This function does not support the SameTimeCompletion , StaggeredTimeCompletion , and StaggeredDistanceCompletion trigger types. Specifying these trigger types will cause the TriggerTypeNotSupported error to be returned.

See also Command Mode

## Overload 3

```cpp
WMX3APIFUNC StartTrqToPos ( unsigned int numCommands , PosCommand * pPosCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_motion.html#a4cc50d7a187036cbe3bfec0fb9f0f4c7

Start absolute triggered position commands for multiple axes that are currently executing torque commands. The trigger conditions can have multiple trigger events.

Parameters [in] numCommands The number of position commands. Each command controls a single axis. [in] pPosCommand A pointer to an array of objects of the PosCommand class that contain the parameters of the position commands. The number of
elements in the array must equal numCommands. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events. This parameter should not be an array.

Remarks

This function executes the StartTrqToPos API function for multiple axes. All commanded axes share the same trigger events.


## SDK 3.7 项目用法

- [trigger](../../../guide/sdk37-compat/trigger.md)
