# wmx3Api::Torque::StartTrq

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Torque
Manual version: 3.6u1

Aliases:
- wmx3Api::Torque::StartTrq
- StartTrq
- wmx3Api::Torque
- WMX3APIFUNC StartTrq(TrqCommand *pTrqCommand);
- Torque
- WMX3APIFUNC StartTrq(unsigned int numCommands, TrqCommand *pTrqCommand);
- WMX3APIFUNC StartTrq(TrqCommand *pTrqCommand, double maxMotorSpeed);

## Signatures

```cpp
WMX3APIFUNC StartTrq ( TrqCommand * pTrqCommand )
```

```cpp
WMX3APIFUNC StartTrq ( TriggerTrqCommand * pTrqCommand )
```

```cpp
WMX3APIFUNC StartTrq ( TrqCommand * pTrqCommand , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartTrq ( unsigned int numCommands , TrqCommand * pTrqCommand )
```

```cpp
WMX3APIFUNC StartTrq ( unsigned int numCommands , TriggerTrqCommand * pTrqCommand )
```

```cpp
WMX3APIFUNC StartTrq ( unsigned int numCommands , TrqCommand * pTrqCommand , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartTrq ( TrqCommand * pTrqCommand , double maxMotorSpeed )
```

```cpp
WMX3APIFUNC StartTrq ( TriggerTrqCommand * pTrqCommand , double maxMotorSpeed )
```

```cpp
WMX3APIFUNC StartTrq ( TrqCommand * pTrqCommand , double maxMotorSpeed , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartTrq ( unsigned int numCommands , TrqCommand * pTrqCommand , double * pMaxMotorSpeed )
```

```cpp
WMX3APIFUNC StartTrq ( unsigned int numCommands , TriggerTrqCommand * pTrqCommand , double * pMaxMotorSpeed )
```

```cpp
WMX3APIFUNC StartTrq ( unsigned int numCommands , TrqCommand * pTrqCommand , double * pMaxMotorSpeed , TriggerEvents * pTriggerEvents )
```

## Overload 1

```cpp
WMX3APIFUNC StartTrq ( TriggerTrqCommand * pTrqCommand )
```

Source: classwmx3_api_1_1_torque.html#a9ac9e48610a9f57c338b4b28838adc5d

Start a triggered torque command.

Parameters [in] pTrqCommand A pointer to an object of the TriggerTrqCommand class that contains the parameters of the triggered torque command.

Remarks

This function will start a torque command. The OperationState of the axis will become Trq .

While executing a torque command, the axis will apply a constant torque in the specified direction. Depending on the load on the axis, the axis position may move during a torque command.

This function can only command axes in the Torque command mode. For additional information, see SetAxisCommandMode .

In order to use this function, the axis must be configured to receive cyclic torque commands. The trqCommandSupport status returned by GetStatus will contain TRUE if the axis is configured to receive cyclic torque commands. Even if the axis
is configured to receive cyclic torque commands, this function will not work if the axis servo does not support torque commands.

The torque argument has units of %.

The motion will begin when the specified trigger condition is satisfied.

See also Trigger Motion

## Overload 2

```cpp
WMX3APIFUNC StartTrq ( TriggerTrqCommand * pTrqCommand , double maxMotorSpeed )
```

Source: classwmx3_api_1_1_torque.html#a67026377ec73c8dfa0e6e364390d3320

Start a triggered torque command and set the maximum motor speed.

Parameters [in] pTrqCommand A pointer to an object of the TriggerTrqCommand class that contains the parameters of the triggered torque command. [in] maxMotorSpeed The maximum motor speed to apply.

Remarks

This function is an overloaded function of StartTrq that also sets the Max Motor Speed parameter. The Max Motor Speed will be fixed to the specified value while this torque command executes. After the torque command is stopped or
overridden, the Max Motor Speed will remain at the specified value until modified by another function. The Max Motor Speed parameter is specified in units of rpm.

## Overload 3

```cpp
WMX3APIFUNC StartTrq ( TrqCommand * pTrqCommand )
```

Source: classwmx3_api_1_1_torque.html#a3048421dae2b1a70fae40bd16e926cda

Start a torque command.

Parameters [in] pTrqCommand A pointer to an object of the TrqCommand class that contains the parameters of the torque command.

Remarks

This function will start a torque command. The OperationState of the axis will become Trq .

While executing a torque command, the axis will apply a constant torque in the specified direction. Depending on the load on the axis, the axis position may move during a torque command.

This function can only command axes in the Torque command mode. For additional information, see SetAxisCommandMode .

In order to use this function, the axis must be configured to receive cyclic torque commands. The trqCommandSupport status returned by GetStatus will contain TRUE if the axis is configured to receive cyclic torque commands. Even if the axis
is configured to receive cyclic torque commands, this function will not work if the axis servo does not support torque commands.

The torque argument has units of %.

## Overload 4

```cpp
WMX3APIFUNC StartTrq ( TrqCommand * pTrqCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_torque.html#a2efce06d4e8548b683b6443e15353244

Start a triggered torque command with multiple trigger events.

Parameters [in] pTrqCommand A pointer to an object of the TrqCommand class that contains the parameters of the torque command. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events.

Remarks

This function will start a torque command. The OperationState of the axis will become Trq .

While executing a torque command, the axis will apply a constant torque in the specified direction. Depending on the load on the axis, the axis position may move during a torque command.

This function can only command axes in the Torque command mode. For additional information, see SetAxisCommandMode .

In order to use this function, the axis must be configured to receive cyclic torque commands. The trqCommandSupport status returned by GetStatus will contain TRUE if the axis is configured to receive cyclic torque commands. Even if the axis
is configured to receive cyclic torque commands, this function will not work if the axis servo does not support torque commands.

The torque argument has units of %.

The motion will begin when the specified multi-event trigger condition is satisfied.

See also Trigger Events

## Overload 5

```cpp
WMX3APIFUNC StartTrq ( TrqCommand * pTrqCommand , double maxMotorSpeed )
```

Source: classwmx3_api_1_1_torque.html#adff87cc8ed64b24ca539a7f938dc6937

Start a torque command and set the maximum motor speed.

Parameters [in] pTrqCommand A pointer to an object of the TrqCommand class that contains the parameters of the torque command. [in] maxMotorSpeed The maximum motor speed to apply.

Remarks

This function is an overloaded function of StartTrq that also sets the Max Motor Speed parameter. The Max Motor Speed will be fixed to the specified value while this torque command executes. After the torque command is stopped or
overridden, the Max Motor Speed will remain at the specified value until modified by another function. The Max Motor Speed parameter is specified in units of rpm.

## Overload 6

```cpp
WMX3APIFUNC StartTrq ( TrqCommand * pTrqCommand , double maxMotorSpeed , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_torque.html#ab4289faa6644fbd837fc3533fb4a5bb2

Start a triggered torque command with multiple trigger events and set the maximum motor speed.

Parameters [in] pTrqCommand A pointer to an object of the TrqCommand class that contains the parameters of the torque command. [in] maxMotorSpeed The maximum motor speed to apply. [in] pTriggerEvents A pointer to an object of the
TriggerEvents class that contains the trigger events.

Remarks

This function is an overloaded function of StartTrq that also sets the Max Motor Speed parameter. The Max Motor Speed will be fixed to the specified value while this torque command executes. After the torque command is stopped or
overridden, the Max Motor Speed will remain at the specified value until modified by another function. The Max Motor Speed parameter is specified in units of rpm.

## Overload 7

```cpp
WMX3APIFUNC StartTrq ( unsigned int numCommands , TriggerTrqCommand * pTrqCommand )
```

Source: classwmx3_api_1_1_torque.html#aa1b3f7c084e57792dd3df385e404d5b9

Start triggered torque commands for multiple axes.

Parameters [in] numCommands The number of torque commands. Each command controls a single axis. [in] pTrqCommand A pointer to an array of objects of the TriggerTrqCommand class that contain the parameters of the triggered torque commands.
The number of elements in the array must equal numCommands.

Remarks

This function executes the StartTrq API function for multiple axes.

The motion will begin for each axis when the specified trigger condition for that axis is satisfied.

See also Trigger Motion

## Overload 8

```cpp
WMX3APIFUNC StartTrq ( unsigned int numCommands , TriggerTrqCommand * pTrqCommand , double * pMaxMotorSpeed )
```

Source: classwmx3_api_1_1_torque.html#a9edbae61bfd485bd89d6e228113d2ead

Start triggered torque commands for multiple axes and set the maximum motor speeds of the commanded axes.

Parameters [in] numCommands The number of torque commands. Each command controls a single axis. [in] pTrqCommand A pointer to an array of objects of the TriggerTrqCommand class that contain the parameters of the triggered torque commands.
The number of elements in the array must equal numCommands. [in] pMaxMotorSpeed A pointer to an array of maximum motor speeds to apply. Each maximum motor speed will be applied to the axis of the torque command of the same index.

Remarks

This function executes the StartTrq API function for multiple axes.

The motion will begin for each axis when the specified trigger condition for that axis is satisfied.

See also Trigger Motion

## Overload 9

```cpp
WMX3APIFUNC StartTrq ( unsigned int numCommands , TrqCommand * pTrqCommand )
```

Source: classwmx3_api_1_1_torque.html#a9a21adffa61b339d766267695c121b5b

Start torque commands for multiple axes.

Parameters [in] numCommands The number of torque commands. Each command controls a single axis. [in] pTrqCommand A pointer to an array of objects of the TrqCommand class that contain the parameters of the torque commands. The number of
elements in the array must equal numCommands.

Remarks

This function executes the StartTrq API function for multiple axes.

## Overload 10

```cpp
WMX3APIFUNC StartTrq ( unsigned int numCommands , TrqCommand * pTrqCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_torque.html#a7cfa0068a7f1742edc6f4e74ff073e48

Start triggered torque commands with multiple trigger events for multiple axes.

Parameters [in] numCommands The number of torque commands. Each command controls a single axis. [in] pTrqCommand A pointer to an array of objects of the TrqCommand class that contain the parameters of the torque commands. The number of
elements in the array must equal numCommands. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events. This parameter should not be an array.

Remarks

This function executes the StartTrq API function for multiple axes.

The motion will begin for all axes when the specified multi-event trigger condition is satisfied.

See also Trigger Events

## Overload 11

```cpp
WMX3APIFUNC StartTrq ( unsigned int numCommands , TrqCommand * pTrqCommand , double * pMaxMotorSpeed )
```

Source: classwmx3_api_1_1_torque.html#ae37f3016b5564f6b7a383fc104f6496e

Start torque commands for multiple axes and set the maximum motor speeds of the commanded axes.

Parameters [in] numCommands The number of torque commands. Each command controls a single axis. [in] pTrqCommand A pointer to an array of objects of the TrqCommand class that contain the parameters of the torque commands. The number of
elements in the array must equal numCommands. [in] pMaxMotorSpeed A pointer to an array of maximum motor speeds to apply. Each maximum motor speed will be applied to the axis of the torque command of the same index.

Remarks

This function executes the StartTrq API function for multiple axes.

## Overload 12

```cpp
WMX3APIFUNC StartTrq ( unsigned int numCommands , TrqCommand * pTrqCommand , double * pMaxMotorSpeed , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_torque.html#a706a842fac945a41fb878d9ee27cebc9

Start triggered torque commands with multiple trigger events for multiple axes and set the maximum motor speeds of the commanded axes.

Parameters [in] numCommands The number of torque commands. Each command controls a single axis. [in] pTrqCommand A pointer to an array of objects of the TrqCommand class that contain the parameters of the torque commands. The number of
elements in the array must equal numCommands. [in] pMaxMotorSpeed A pointer to an array of maximum motor speeds to apply. Each maximum motor speed will be applied to the axis of the torque command of the same index. [in] pTriggerEvents A
pointer to an object of the TriggerEvents class that contains the trigger events. This parameter should not be an array.

Remarks

This function executes the StartTrq API function for multiple axes.

The motion will begin for all axes when the specified multi-event trigger condition is satisfied.

See also Trigger Events
