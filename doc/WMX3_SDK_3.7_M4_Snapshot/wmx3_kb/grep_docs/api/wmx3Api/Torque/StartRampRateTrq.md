# wmx3Api::Torque::StartRampRateTrq

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Torque
Manual version: 3.6u1

Aliases:
- wmx3Api::Torque::StartRampRateTrq
- StartRampRateTrq
- wmx3Api::Torque
- WMX3APIFUNC StartRampRateTrq(TrqCommand *pTrqCommand, double rampRate);
- Torque
- WMX3APIFUNC StartRampRateTrq(TrqCommand *pTrqCommand, double rampRate, double maxMotorSpeed);

## Signatures

```cpp
WMX3APIFUNC StartRampRateTrq ( TrqCommand * pTrqCommand , double rampRate )
```

```cpp
WMX3APIFUNC StartRampRateTrq ( TriggerTrqCommand * pTrqCommand , double rampRate )
```

```cpp
WMX3APIFUNC StartRampRateTrq ( TrqCommand * pTrqCommand , double rampRate , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartRampRateTrq ( unsigned int numCommands , RampRateTrqCommand * pRampRateTrqCommand )
```

```cpp
WMX3APIFUNC StartRampRateTrq ( unsigned int numCommands , TriggerRampRateTrqCommand * pRampRateTrqCommand )
```

```cpp
WMX3APIFUNC StartRampRateTrq ( unsigned int numCommands , RampRateTrqCommand * pRampRateTrqCommand , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartRampRateTrq ( TrqCommand * pTrqCommand , double rampRate , double maxMotorSpeed )
```

```cpp
WMX3APIFUNC StartRampRateTrq ( TriggerTrqCommand * pTrqCommand , double rampRate , double maxMotorSpeed )
```

```cpp
WMX3APIFUNC StartRampRateTrq ( TrqCommand * pTrqCommand , double rampRate , double maxMotorSpeed , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartRampRateTrq ( unsigned int numCommands , RampRateTrqCommand * pRampRateTrqCommand , double * pMaxMotorSpeed )
```

```cpp
WMX3APIFUNC StartRampRateTrq ( unsigned int numCommands , TriggerRampRateTrqCommand * pRampRateTrqCommand , double * pMaxMotorSpeed )
```

```cpp
WMX3APIFUNC StartRampRateTrq ( unsigned int numCommands , RampRateTrqCommand * pRampRateTrqCommand , double * pMaxMotorSpeed , TriggerEvents * pTriggerEvents )
```

## Overload 1

```cpp
WMX3APIFUNC StartRampRateTrq ( TriggerTrqCommand * pTrqCommand , double rampRate )
```

Source: classwmx3_api_1_1_torque.html#a37b6a9215e6361bf0771959b8aec4280

Start a triggered torque command in which the torque is changed at a specified rate.

Parameters [in] pTrqCommand A pointer to an object of the TriggerTrqCommand class that contains the parameters of the triggered torque command. [in] rampRate The rate at which the torque is changed, in units of % per second.

Remarks

This function will start a torque command. Compared to the StartTrq function, the torque will change at the specified rate until the target torque is reached.

This function can command an axis that is already executing a torque command. Other torque commands can override this torque command, even while the torque is still changing.

The motion will begin when the specified trigger condition is satisfied.

See also Trigger Motion

## Overload 2

```cpp
WMX3APIFUNC StartRampRateTrq ( TriggerTrqCommand * pTrqCommand , double rampRate , double maxMotorSpeed )
```

Source: classwmx3_api_1_1_torque.html#a4044a07a31040fbec6cb9ae643a9f840

Start a triggered torque command in which the torque is changed at a specified rate and set the maximum motor speed.

Parameters [in] pTrqCommand A pointer to an object of the TriggerTrqCommand class that contains the parameters of the triggered torque command. [in] rampRate The rate at which the torque is changed, in units of % per second. [in]
maxMotorSpeed The maximum motor speed to apply.

Remarks

This function is an overloaded function of StartRampRateTrq that also sets the Max Motor Speed parameter. The Max Motor Speed will be fixed to the specified value while this torque command executes. After the torque command is stopped or
overridden, the Max Motor Speed will remain at the specified value until modified by another function. The Max Motor Speed parameter is specified in units of rpm.

## Overload 3

```cpp
WMX3APIFUNC StartRampRateTrq ( TrqCommand * pTrqCommand , double rampRate )
```

Source: classwmx3_api_1_1_torque.html#a77870f0d06119577187a905e109c8f04

Start a torque command in which the torque is changed at a specified rate.

Parameters [in] pTrqCommand A pointer to an object of the TrqCommand class that contains the parameters of the torque command. [in] rampRate The rate at which the torque is changed, in units of % per second.

Remarks

This function will start a torque command. Compared to the StartTrq function, the torque will change at the specified rate until the target torque is reached.

This function can command an axis that is already executing a torque command. Other torque commands can override this torque command, even while the torque is still changing.

## Overload 4

```cpp
WMX3APIFUNC StartRampRateTrq ( TrqCommand * pTrqCommand , double rampRate , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_torque.html#ad0f6ef76a6286cc2f66626874fb06547

Start a triggered torque command with multiple trigger events in which the torque is changed at a specified rate.

Parameters [in] pTrqCommand A pointer to an object of the TrqCommand class that contains the parameters of the torque command. [in] rampRate The rate at which the torque is changed, in units of % per second. [in] pTriggerEvents A pointer to
an object of the TriggerEvents class that contains the trigger events.

Remarks

This function will start a torque command. Compared to the StartTrq function, the torque will change at the specified rate until the target torque is reached.

This function can command an axis that is already executing a torque command. Other torque commands can override this torque command, even while the torque is still changing.

The motion will begin when the specified multi-event trigger condition is satisfied.

See also Trigger Events

## Overload 5

```cpp
WMX3APIFUNC StartRampRateTrq ( TrqCommand * pTrqCommand , double rampRate , double maxMotorSpeed )
```

Source: classwmx3_api_1_1_torque.html#abdd3cb0ea3d4e2be2f2d7d36b1479835

Start a torque command in which the torque is changed at a specified rate and set the maximum motor speed.

Parameters [in] pTrqCommand A pointer to an object of the TrqCommand class that contains the parameters of the torque command. [in] rampRate The rate at which the torque is changed, in units of % per second. [in] maxMotorSpeed The maximum
motor speed to apply.

Remarks

This function is an overloaded function of StartRampRateTrq that also sets the Max Motor Speed parameter. The Max Motor Speed will be fixed to the specified value while this torque command executes. After the torque command is stopped or
overridden, the Max Motor Speed will remain at the specified value until modified by another function. The Max Motor Speed parameter is specified in units of rpm.

## Overload 6

```cpp
WMX3APIFUNC StartRampRateTrq ( TrqCommand * pTrqCommand , double rampRate , double maxMotorSpeed , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_torque.html#a8a400169c64f7c85c540db90aa7d1165

Start a triggered torque command with multiple trigger events in which the torque is changed at a specified rate and set the maximum motor speed.

Parameters [in] pTrqCommand A pointer to an object of the TrqCommand class that contains the parameters of the torque command. [in] rampRate The rate at which the torque is changed, in units of % per second. [in] maxMotorSpeed The maximum
motor speed to apply. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events.

Remarks

This function is an overloaded function of StartRampRateTrq that also sets the Max Motor Speed parameter. The Max Motor Speed will be fixed to the specified value while this torque command executes. After the torque command is stopped or
overridden, the Max Motor Speed will remain at the specified value until modified by another function. The Max Motor Speed parameter is specified in units of rpm.

## Overload 7

```cpp
WMX3APIFUNC StartRampRateTrq ( unsigned int numCommands , RampRateTrqCommand * pRampRateTrqCommand )
```

Source: classwmx3_api_1_1_torque.html#a23093609e98817792a1c44deea22dbd6

Start torque commands in which the torque is changed at a specified rate for multiple axes.

Parameters [in] numCommands The number of torque commands. Each command controls a single axis. [in] pRampRateTrqCommand A pointer to an array of objects of the RampRateTrqCommand class that contain the parameters of the torque commands.
The number of elements in the array must equal numCommands.

Remarks

This function executes the StartRampRateTrq API function for multiple axes.

## Overload 8

```cpp
WMX3APIFUNC StartRampRateTrq ( unsigned int numCommands , RampRateTrqCommand * pRampRateTrqCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_torque.html#a2c67cb012a182c0073aa90c5f3c5ca5d

Start triggered torque commands with multiple trigger events in which the torque is changed at a specified rate for multiple axes.

Parameters [in] numCommands The number of torque commands. Each command controls a single axis. [in] pRampRateTrqCommand A pointer to an array of objects of the RampRateTrqCommand class that contain the parameters of the torque commands.
The number of elements in the array must equal numCommands. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events. This parameter should not be an array.

Remarks

This function executes the StartRampRateTrq API function for multiple axes.

The motion will begin for all axes when the specified multi-event trigger condition is satisfied.

See also Trigger Events

## Overload 9

```cpp
WMX3APIFUNC StartRampRateTrq ( unsigned int numCommands , RampRateTrqCommand * pRampRateTrqCommand , double * pMaxMotorSpeed )
```

Source: classwmx3_api_1_1_torque.html#afa0ecdd8e9dda65672fc21a3ee67db59

Start torque commands in which the torque is changed at a specified rate for multiple axes and set the maximum motor speeds of the commanded axes.

Parameters [in] numCommands The number of torque commands. Each command controls a single axis. [in] pRampRateTrqCommand A pointer to an array of objects of the RampRateTrqCommand class that contain the parameters of the torque commands.
The number of elements in the array must equal numCommands. [in] pMaxMotorSpeed A pointer to an array of maximum motor speeds to apply. Each maximum motor speed will be applied to the axis of the torque command of the same index.

Remarks

This function executes the StartRampRateTrq API function for multiple axes.

## Overload 10

```cpp
WMX3APIFUNC StartRampRateTrq ( unsigned int numCommands , RampRateTrqCommand * pRampRateTrqCommand , double * pMaxMotorSpeed , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_torque.html#ad3701ddb80906a147a1a791e39493d5f

Start triggered torque commands with multiple trigger events in which the torque is changed at a specified rate for multiple axes and set the maximum motor speeds of the commanded axes.

Parameters [in] numCommands The number of torque commands. Each command controls a single axis. [in] pRampRateTrqCommand A pointer to an array of objects of the RampRateTrqCommand class that contain the parameters of the torque commands.
The number of elements in the array must equal numCommands. [in] pMaxMotorSpeed A pointer to an array of maximum motor speeds to apply. Each maximum motor speed will be applied to the axis of the torque command of the same index. [in]
pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events. This parameter should not be an array.

Remarks

This function executes the StartRampRateTrq API function for multiple axes.

The motion will begin for all axes when the specified multi-event trigger condition is satisfied.

See also Trigger Events

## Overload 11

```cpp
WMX3APIFUNC StartRampRateTrq ( unsigned int numCommands , TriggerRampRateTrqCommand * pRampRateTrqCommand )
```

Source: classwmx3_api_1_1_torque.html#a2064bdf9db03c5b040955fdc1be2103a

Start triggered torque commands in which the torque is changed at a specified rate for multiple axes.

Parameters [in] numCommands The number of torque commands. Each command controls a single axis. [in] pRampRateTrqCommand A pointer to an array of objects of the TriggerRampRateTrqCommand class that contain the parameters of the triggered
torque commands. The number of elements in the array must equal numCommands.

Remarks

This function executes the StartRampRateTrq API function for multiple axes.

The motion will begin for each axis when the specified trigger condition for that axis is satisfied.

See also Trigger Motion

## Overload 12

```cpp
WMX3APIFUNC StartRampRateTrq ( unsigned int numCommands , TriggerRampRateTrqCommand * pRampRateTrqCommand , double * pMaxMotorSpeed )
```

Source: classwmx3_api_1_1_torque.html#a63b50238a0edd1e2ed1f0ae97a29f648

Start triggered torque commands in which the torque is changed at a specified rate for multiple axes and set the maximum motor speeds of the commanded axes.

Parameters [in] numCommands The number of torque commands. Each command controls a single axis. [in] pRampRateTrqCommand A pointer to an array of objects of the TriggerRampRateTrqCommand class that contain the parameters of the triggered
torque commands. The number of elements in the array must equal numCommands. [in] pMaxMotorSpeed A pointer to an array of maximum motor speeds to apply. Each maximum motor speed will be applied to the axis of the torque command of the same
index.

Remarks

This function executes the StartRampRateTrq API function for multiple axes.

The motion will begin for each axis when the specified trigger condition for that axis is satisfied.

See also Trigger Motion
