# wmx3Api::Torque::StartVelToRampRateTrq

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Torque
Manual version: 3.6u1

Aliases:
- wmx3Api::Torque::StartVelToRampRateTrq
- StartVelToRampRateTrq
- wmx3Api::Torque
- Torque

## Signatures

```cpp
WMX3APIFUNC StartVelToRampRateTrq ( TrqCommand * pTrqCommand , double rampRate , Trigger * pTrigger )
```

```cpp
WMX3APIFUNC StartVelToRampRateTrq ( unsigned int numCommands , TriggerRampRateTrqCommand * pTriggerRampRateTrqCommand )
```

```cpp
WMX3APIFUNC StartVelToRampRateTrq ( TrqCommand * pTrqCommand , double rampRate , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartVelToRampRateTrq ( unsigned int numCommands , RampRateTrqCommand * pRampRateTrqCommand , TriggerEvents * pTriggerEvents )
```

## Overload 1

```cpp
WMX3APIFUNC StartVelToRampRateTrq ( TrqCommand * pTrqCommand , double rampRate , Trigger * pTrigger )
```

Source: classwmx3_api_1_1_torque.html#a955179044266564b57f9489723921977

Start a triggered torque command in which the torque is changed at a specified rate for an axis that is currently executing a velocity command.

Parameters [in] pTrqCommand A pointer to an object of the TrqCommand class that contains the parameters of the torque command. [in] rampRate The rate at which the torque is changed, in units of % per second. [in] pTrigger A pointer to an
object of the Trigger class that specifies the trigger condition.

Remarks

This function will override a velocity command with a torque command when the trigger condition is satisfied. Compared to the StartVelToTrq function, the torque will change at the specified rate until the target torque is reached.

When the trigger condition is satisfied, the torque command will equal the Actual Torque . The commanded torque will change at the specified rate until the target torque is reached. Other torque commands can override this torque command,
even while the torque is still changing.

## Overload 2

```cpp
WMX3APIFUNC StartVelToRampRateTrq ( TrqCommand * pTrqCommand , double rampRate , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_torque.html#a166dcb451fd75389c04448b76da17002

Start a triggered torque command in which the torque is changed at a specified rate for an axis that is currently executing a velocity command.

Parameters [in] pTrqCommand A pointer to an object of the TrqCommand class that contains the parameters of the torque command. [in] rampRate The rate at which the torque is changed, in units of % per second. [in] pTriggerEvents A pointer to
an object of the TriggerEvents class that contains the trigger events.

Remarks

This function will override a velocity command with a torque command when the multiple event trigger condition is satisfied. Compared to the StartVelToTrq function, the torque will change at the specified rate until the target torque is
reached.

When the trigger condition is satisfied, the torque command will equal the Actual Torque . The commanded torque will change at the specified rate until the target torque is reached. Other torque commands can override this torque command,
even while the torque is still changing.

## Overload 3

```cpp
WMX3APIFUNC StartVelToRampRateTrq ( unsigned int numCommands , RampRateTrqCommand * pRampRateTrqCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_torque.html#a8765783dfb39c3085dbbafb2292cd4b9

Start triggered torque commands in which the torque is changed at a specified rate for multiple axes that are currently executing velocity commands. The trigger conditions can have multiple trigger events.

Parameters [in] numCommands The number of torque commands. Each command controls a single axis. [in] pRampRateTrqCommand A pointer to an array of objects of the RampRateTrqCommand class that contain the parameters of the torque commands.
The number of elements in the array must equal numCommands. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events. This parameter should not be an array.

Remarks

This function executes the StartVelToRampRateTrq API function for multiple axes. All commanded axes share the same trigger events.

## Overload 4

```cpp
WMX3APIFUNC StartVelToRampRateTrq ( unsigned int numCommands , TriggerRampRateTrqCommand * pTriggerRampRateTrqCommand )
```

Source: classwmx3_api_1_1_torque.html#a7eade072f1cd37c704c5875ddd89acc3

Start triggered torque commands in which the torque is changed at a specified rate for multiple axes that are currently executing velocity commands.

Parameters [in] numCommands The number of torque commands. Each command controls a single axis. [in] pTriggerRampRateTrqCommand A pointer to an array of objects of the TriggerRampRateTrqCommand class that contain the parameters of the
triggered torque commands. The number of elements in the array must equal numCommands.

Remarks

This function executes the StartVelToRampRateTrq API function for multiple axes.
