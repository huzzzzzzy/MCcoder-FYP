# wmx3Api::Torque::StartRampTimeTrq

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Torque
Manual version: 3.6u1

Aliases:
- wmx3Api::Torque::StartRampTimeTrq
- StartRampTimeTrq
- wmx3Api::Torque
- WMX3APIFUNC StartRampTimeTrq(TrqCommand *pTrqCommand, unsigned int rampCycleTime);
- Torque
- WMX3APIFUNC StartRampTimeTrq(TrqCommand *pTrqCommand, unsigned int rampCycleTime, double maxMotorSpeed);

## Signatures

```cpp
WMX3APIFUNC StartRampTimeTrq ( TrqCommand * pTrqCommand , unsigned int rampCycleTime )
```

```cpp
WMX3APIFUNC StartRampTimeTrq ( TriggerTrqCommand * pTrqCommand , unsigned int rampCycleTime )
```

```cpp
WMX3APIFUNC StartRampTimeTrq ( TrqCommand * pTrqCommand , unsigned int rampCycleTime , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartRampTimeTrq ( unsigned int numCommands , RampTimeTrqCommand * pRampTimeTrqCommand )
```

```cpp
WMX3APIFUNC StartRampTimeTrq ( unsigned int numCommands , TriggerRampTimeTrqCommand * pRampTimeTrqCommand )
```

```cpp
WMX3APIFUNC StartRampTimeTrq ( unsigned int numCommands , RampTimeTrqCommand * pRampTimeTrqCommand , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartRampTimeTrq ( TrqCommand * pTrqCommand , unsigned int rampCycleTime , double maxMotorSpeed )
```

```cpp
WMX3APIFUNC StartRampTimeTrq ( TriggerTrqCommand * pTrqCommand , unsigned int rampCycleTime , double maxMotorSpeed )
```

```cpp
WMX3APIFUNC StartRampTimeTrq ( TrqCommand * pTrqCommand , unsigned int rampCycleTime , double maxMotorSpeed , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartRampTimeTrq ( unsigned int numCommands , RampTimeTrqCommand * pRampTimeTrqCommand , double * pMaxMotorSpeed )
```

```cpp
WMX3APIFUNC StartRampTimeTrq ( unsigned int numCommands , TriggerRampTimeTrqCommand * pRampTimeTrqCommand , double * pMaxMotorSpeed )
```

```cpp
WMX3APIFUNC StartRampTimeTrq ( unsigned int numCommands , RampTimeTrqCommand * pRampTimeTrqCommand , double * pMaxMotorSpeed , TriggerEvents * pTriggerEvents )
```

## Overload 1

```cpp
WMX3APIFUNC StartRampTimeTrq ( TriggerTrqCommand * pTrqCommand , unsigned int rampCycleTime )
```

Source: classwmx3_api_1_1_torque.html#ac484418d51e8ec5fd91c0468c2228c62

Start a triggered torque command in which the torque is changed over time.

Parameters [in] pTrqCommand A pointer to an object of the TriggerTrqCommand class that contains the parameters of the triggered torque command. [in] rampCycleTime The number of communication cycles that the torque will be changed over. If 0
or 1 is specified, the torque will be changed over 1 cycle.

Remarks

This function will start a torque command. Compared to the StartTrq function, the torque will be changed over a number of communication cycles.

The Cycle Time Milliseconds status obtained with GetStatus can be used to find the number of milliseconds per communication cycle.

The torque will change at a constant rate over the specified time. This rate is dependent on the target torque and the current torque command of the axis. This function can command an axis that is already executing a torque command. Other
torque commands can override this torque command, even while the torque is still changing.

The motion will begin when the specified trigger condition is satisfied.

See also Trigger Motion

## Overload 2

```cpp
WMX3APIFUNC StartRampTimeTrq ( TriggerTrqCommand * pTrqCommand , unsigned int rampCycleTime , double maxMotorSpeed )
```

Source: classwmx3_api_1_1_torque.html#a06623cf76e791ee8b815d033d0f9eaa0

Start a triggered torque command in which the torque is changed over time and set the maximum motor speed.

Parameters [in] pTrqCommand A pointer to an object of the TriggerTrqCommand class that contains the parameters of the triggered torque command. [in] rampCycleTime The number of communication cycles that the torque will be changed over. If 0
or 1 is specified, the torque will be changed over 1 cycle. [in] maxMotorSpeed The maximum motor speed to apply.

Remarks

This function is an overloaded function of StartRampTimeTrq that also sets the Max Motor Speed parameter. The Max Motor Speed will be fixed to the specified value while this torque command executes. After the torque command is stopped or
overridden, the Max Motor Speed will remain at the specified value until modified by another function. The Max Motor Speed parameter is specified in units of rpm.

## Overload 3

```cpp
WMX3APIFUNC StartRampTimeTrq ( TrqCommand * pTrqCommand , unsigned int rampCycleTime )
```

Source: classwmx3_api_1_1_torque.html#a0ee8f96dadc37051a9b10f8fc23dc65c

Start a torque command in which the torque is changed over time.

Parameters [in] pTrqCommand A pointer to an object of the TrqCommand class that contains the parameters of the torque command. [in] rampCycleTime The number of communication cycles that the torque will be changed over. If 0 or 1 is
specified, the torque will be changed over 1 cycle.

Remarks

This function will start a torque command. Compared to the StartTrq function, the torque will be changed over a number of communication cycles.

The Cycle Time Milliseconds status obtained with GetStatus can be used to find the number of milliseconds per communication cycle.

The torque will change at a constant rate over the specified time. This rate is dependent on the target torque and the current torque command of the axis. This function can command an axis that is already executing a torque command. Other
torque commands can override this torque command, even while the torque is still changing.

## Overload 4

```cpp
WMX3APIFUNC StartRampTimeTrq ( TrqCommand * pTrqCommand , unsigned int rampCycleTime , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_torque.html#a2f6ae108dad9bf4f9ded5e98f33e774e

Start a triggered torque command with multiple trigger events in which the torque is changed over time.

Parameters [in] pTrqCommand A pointer to an object of the TrqCommand class that contains the parameters of the torque command. [in] rampCycleTime The number of communication cycles that the torque will be changed over. If 0 or 1 is
specified, the torque will be changed over 1 cycle. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events.

Remarks

This function will start a torque command. Compared to the StartTrq function, the torque will be changed over a number of communication cycles.

The Cycle Time Milliseconds status obtained with GetStatus can be used to find the number of milliseconds per communication cycle.

The torque will change at a constant rate over the specified time. This rate is dependent on the target torque and the current torque command of the axis. This function can command an axis that is already executing a torque command. Other
torque commands can override this torque command, even while the torque is still changing.

The motion will begin when the specified multi-event trigger condition is satisfied.

See also Trigger Events

## Overload 5

```cpp
WMX3APIFUNC StartRampTimeTrq ( TrqCommand * pTrqCommand , unsigned int rampCycleTime , double maxMotorSpeed )
```

Source: classwmx3_api_1_1_torque.html#af04ba115744fd0ff93177dcc8a3b0e7c

Start a torque command in which the torque is changed over time and set the maximum motor speed.

Parameters [in] pTrqCommand A pointer to an object of the TrqCommand class that contains the parameters of the torque command. [in] rampCycleTime The number of communication cycles that the torque will be changed over. If 0 or 1 is
specified, the torque will be changed over 1 cycle. [in] maxMotorSpeed The maximum motor speed to apply.

Remarks

This function is an overloaded function of StartRampTimeTrq that also sets the Max Motor Speed parameter. The Max Motor Speed will be fixed to the specified value while this torque command executes. After the torque command is stopped or
overridden, the Max Motor Speed will remain at the specified value until modified by another function. The Max Motor Speed parameter is specified in units of rpm.

## Overload 6

```cpp
WMX3APIFUNC StartRampTimeTrq ( TrqCommand * pTrqCommand , unsigned int rampCycleTime , double maxMotorSpeed , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_torque.html#a12e549be80f4671311b05693a895e578

Start a triggered torque command with multiple trigger events in which the torque is changed over time and set the maximum motor speed.

Parameters [in] pTrqCommand A pointer to an object of the TrqCommand class that contains the parameters of the torque command. [in] rampCycleTime The number of communication cycles that the torque will be changed over. If 0 or 1 is
specified, the torque will be changed over 1 cycle. [in] maxMotorSpeed The maximum motor speed to apply. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events.

Remarks

This function is an overloaded function of StartRampTimeTrq that also sets the Max Motor Speed parameter. The Max Motor Speed will be fixed to the specified value while this torque command executes. After the torque command is stopped or
overridden, the Max Motor Speed will remain at the specified value until modified by another function. The Max Motor Speed parameter is specified in units of rpm.

## Overload 7

```cpp
WMX3APIFUNC StartRampTimeTrq ( unsigned int numCommands , RampTimeTrqCommand * pRampTimeTrqCommand )
```

Source: classwmx3_api_1_1_torque.html#aed41609b7bb4154952f0d4c5a2ffa1d5

Start torque commands in which the torque is changed over time for multiple axes.

Parameters [in] numCommands The number of torque commands. Each command controls a single axis. [in] pRampTimeTrqCommand A pointer to an array of objects of the RampTimeTrqCommand class that contain the parameters of the torque commands.
The number of elements in the array must equal numCommands.

Remarks

This function executes the StartRampTimeTrq API function for multiple axes.

## Overload 8

```cpp
WMX3APIFUNC StartRampTimeTrq ( unsigned int numCommands , RampTimeTrqCommand * pRampTimeTrqCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_torque.html#a275218ee95a82a8cf1b00f5445120fd2

Start triggered torque commands with multiple trigger events in which the torque is changed over time for multiple axes.

Parameters [in] numCommands The number of torque commands. Each command controls a single axis. [in] pRampTimeTrqCommand A pointer to an array of objects of the RampTimeTrqCommand class that contain the parameters of the torque commands.
The number of elements in the array must equal numCommands. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events. This parameter should not be an array.

Remarks

This function executes the StartRampTimeTrq API function for multiple axes.

The motion will begin for all axes when the specified multi-event trigger condition is satisfied.

See also Trigger Events

## Overload 9

```cpp
WMX3APIFUNC StartRampTimeTrq ( unsigned int numCommands , RampTimeTrqCommand * pRampTimeTrqCommand , double * pMaxMotorSpeed )
```

Source: classwmx3_api_1_1_torque.html#a254447141513233f3145c9e29e72f8b8

Start torque commands in which the torque is changed over time for multiple axes and set the maximum motor speeds of the commanded axes.

Parameters [in] numCommands The number of torque commands. Each command controls a single axis. [in] pRampTimeTrqCommand A pointer to an array of objects of the RampTimeTrqCommand class that contain the parameters of the torque commands.
The number of elements in the array must equal numCommands. [in] pMaxMotorSpeed A pointer to an array of maximum motor speeds to apply. Each maximum motor speed will be applied to the axis of the torque command of the same index.

Remarks

This function executes the StartRampTimeTrq API function for multiple axes.

## Overload 10

```cpp
WMX3APIFUNC StartRampTimeTrq ( unsigned int numCommands , RampTimeTrqCommand * pRampTimeTrqCommand , double * pMaxMotorSpeed , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_torque.html#af23a13fac27388c3e070d94cb9279fb9

Start triggered torque commands with multiple trigger events in which the torque is changed over time for multiple axes and set the maximum motor speeds of the commanded axes.

Parameters [in] numCommands The number of torque commands. Each command controls a single axis. [in] pRampTimeTrqCommand A pointer to an array of objects of the RampTimeTrqCommand class that contain the parameters of the torque commands.
The number of elements in the array must equal numCommands. [in] pMaxMotorSpeed A pointer to an array of maximum motor speeds to apply. Each maximum motor speed will be applied to the axis of the torque command of the same index. [in]
pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events. This parameter should not be an array.

Remarks

This function executes the StartRampTimeTrq API function for multiple axes.

The motion will begin for all axes when the specified multi-event trigger condition is satisfied.

See also Trigger Events

## Overload 11

```cpp
WMX3APIFUNC StartRampTimeTrq ( unsigned int numCommands , TriggerRampTimeTrqCommand * pRampTimeTrqCommand )
```

Source: classwmx3_api_1_1_torque.html#a454a50697f00d6e53ecff019587e92eb

Start triggered torque commands in which the torque is changed over time for multiple axes.

Parameters [in] numCommands The number of torque commands. Each command controls a single axis. [in] pRampTimeTrqCommand A pointer to an array of objects of the TriggerRampTimeTrqCommand class that contain the parameters of the triggered
torque commands. The number of elements in the array must equal numCommands.

Remarks

This function executes the StartRampTimeTrq API function for multiple axes.

The motion will begin for each axis when the specified trigger condition for that axis is satisfied.

See also Trigger Motion

## Overload 12

```cpp
WMX3APIFUNC StartRampTimeTrq ( unsigned int numCommands , TriggerRampTimeTrqCommand * pRampTimeTrqCommand , double * pMaxMotorSpeed )
```

Source: classwmx3_api_1_1_torque.html#af68aad8d6b94ea0fb9a3a85037c5427a

Start triggered torque commands in which the torque is changed over time for multiple axes and set the maximum motor speeds of the commanded axes.

Parameters [in] numCommands The number of torque commands. Each command controls a single axis. [in] pRampTimeTrqCommand A pointer to an array of objects of the TriggerRampTimeTrqCommand class that contain the parameters of the triggered
torque commands. The number of elements in the array must equal numCommands. [in] pMaxMotorSpeed A pointer to an array of maximum motor speeds to apply. Each maximum motor speed will be applied to the axis of the torque command of the same
index.

Remarks

This function executes the StartRampTimeTrq API function for multiple axes.

The motion will begin for each axis when the specified trigger condition for that axis is satisfied.

See also Trigger Motion
