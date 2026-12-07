# wmx3Api::Torque::StartVelToRampTimeTrq

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Torque
Manual version: 3.6u1

Aliases:
- wmx3Api::Torque::StartVelToRampTimeTrq
- StartVelToRampTimeTrq
- wmx3Api::Torque
- Torque

## Signatures

```cpp
WMX3APIFUNC StartVelToRampTimeTrq ( TrqCommand * pTrqCommand , unsigned int rampCycleTime , Trigger * pTrigger )
```

```cpp
WMX3APIFUNC StartVelToRampTimeTrq ( unsigned int numCommands , TriggerRampTimeTrqCommand * pTriggerRampTimeTrqCommand )
```

```cpp
WMX3APIFUNC StartVelToRampTimeTrq ( TrqCommand * pTrqCommand , unsigned int rampCycleTime , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartVelToRampTimeTrq ( unsigned int numCommands , RampTimeTrqCommand * pRampTimeTrqCommand , TriggerEvents * pTriggerEvents )
```

## Overload 1

```cpp
WMX3APIFUNC StartVelToRampTimeTrq ( TrqCommand * pTrqCommand , unsigned int rampCycleTime , Trigger * pTrigger )
```

Source: classwmx3_api_1_1_torque.html#a6c91460ec4d1ade414700616dcd92254

Start a triggered torque command in which the torque is changed over time for an axis that is currently executing a velocity command.

Parameters [in] pTrqCommand A pointer to an object of the TrqCommand class that contains the parameters of the torque command. [in] rampCycleTime The number of communication cycles that the torque will be changed over. If 0 or 1 is
specified, the torque will be changed over 1 cycle. [in] pTrigger A pointer to an object of the Trigger class that specifies the trigger condition.

Remarks

This function will override a velocity command with a torque command when the trigger condition is satisfied. Compared to the StartVelToTrq function, the torque will be changed over a number of communication cycles.

The Cycle Time Milliseconds status obtained with GetStatus can be used to find the number of milliseconds per communication cycle.

When the trigger condition is satisfied, the torque command will equal the Actual Torque . The commanded torque will change at a constant rate over the specified time. This rate is dependent on the target torque and the Actual Torque at the
time that the trigger condition is satisfied. Other torque commands can override this torque command, even while the torque is still changing.

## Overload 2

```cpp
WMX3APIFUNC StartVelToRampTimeTrq ( TrqCommand * pTrqCommand , unsigned int rampCycleTime , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_torque.html#acbe11ad5aa060616a0022a6b32d73235

Start a triggered torque command in which the torque is changed over time for an axis that is currently executing a velocity command.

Parameters [in] pTrqCommand A pointer to an object of the TrqCommand class that contains the parameters of the torque command. [in] rampCycleTime The number of communication cycles that the torque will be changed over. If 0 or 1 is
specified, the torque will be changed over 1 cycle. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events.

Remarks

This function will override a velocity command with a torque command when the multiple event trigger condition is satisfied. Compared to the StartVelToTrq function, the torque will be changed over a number of communication cycles.

The Cycle Time Milliseconds status obtained with GetStatus can be used to find the number of milliseconds per communication cycle.

When the trigger condition is satisfied, the torque command will equal the Actual Torque . The commanded torque will change at a constant rate over the specified time. This rate is dependent on the target torque and the Actual Torque at the
time that the trigger condition is satisfied. Other torque commands can override this torque command, even while the torque is still changing.

## Overload 3

```cpp
WMX3APIFUNC StartVelToRampTimeTrq ( unsigned int numCommands , RampTimeTrqCommand * pRampTimeTrqCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_torque.html#a72e36646fd71b8e125e14a0a8170fa3a

Start triggered torque commands in which the torque is changed over time for multiple axes that are currently executing velocity commands. The trigger conditions can have multiple trigger events.

Parameters [in] numCommands The number of torque commands. Each command controls a single axis. [in] pRampTimeTrqCommand A pointer to an array of objects of the RampTimeTrqCommand class that contain the parameters of the torque commands.
The number of elements in the array must equal numCommands. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events. This parameter should not be an array.

Remarks

This function executes the StartVelToRampTimeTrq API function for multiple axes. All commanded axes share the same trigger events.

## Overload 4

```cpp
WMX3APIFUNC StartVelToRampTimeTrq ( unsigned int numCommands , TriggerRampTimeTrqCommand * pTriggerRampTimeTrqCommand )
```

Source: classwmx3_api_1_1_torque.html#a2b73dbab9d7d7631f2976d9bd50a2774

Start triggered torque commands in which the torque is changed over time for multiple axes that are currently executing velocity commands.

Parameters [in] numCommands The number of torque commands. Each command controls a single axis. [in] pTriggerRampTimeTrqCommand A pointer to an array of objects of the TriggerRampTimeTrqCommand class that contain the parameters of the
triggered torque commands. The number of elements in the array must equal numCommands.

Remarks

This function executes the StartVelToRampTimeTrq API function for multiple axes.
