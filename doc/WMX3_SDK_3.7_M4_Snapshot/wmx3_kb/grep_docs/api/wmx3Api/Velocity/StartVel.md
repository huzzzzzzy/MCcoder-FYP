# wmx3Api::Velocity::StartVel

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Velocity
Manual version: 3.6u1

Aliases:
- wmx3Api::Velocity::StartVel
- StartVel
- wmx3Api::Velocity
- WMX3APIFUNC StartVel(VelCommand *pVelCommand);
- Velocity
- WMX3APIFUNC StartVel(TimedVelCommand *pTimedVelCommand);
- WMX3APIFUNC StartVel(VelCommand *pVelCommand, double maxTrqLimit);
- WMX3APIFUNC StartVel(unsigned int numCommands, VelCommand *pVelCommand);
- WMX3APIFUNC StartVel(unsigned int numCommands, TimedVelCommand *pTimedVelCommand);

## Signatures

```cpp
WMX3APIFUNC StartVel ( VelCommand * pVelCommand )
```

```cpp
WMX3APIFUNC StartVel ( TimedVelCommand * pTimedVelCommand )
```

```cpp
WMX3APIFUNC StartVel ( TriggerVelCommand * pVelCommand )
```

```cpp
WMX3APIFUNC StartVel ( TriggerTimedVelCommand * pTimedVelCommand )
```

```cpp
WMX3APIFUNC StartVel ( VelCommand * pVelCommand , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartVel ( TimedVelCommand * pTimedVelCommand , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartVel ( VelCommand * pVelCommand , double maxTrqLimit )
```

```cpp
WMX3APIFUNC StartVel ( TimedVelCommand * pTimedVelCommand , double maxTrqLimit )
```

```cpp
WMX3APIFUNC StartVel ( TriggerVelCommand * pVelCommand , double maxTrqLimit )
```

```cpp
WMX3APIFUNC StartVel ( TriggerTimedVelCommand * pTimedVelCommand , double maxTrqLimit )
```

```cpp
WMX3APIFUNC StartVel ( VelCommand * pVelCommand , double maxTrqLimit , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartVel ( TimedVelCommand * pTimedVelCommand , double maxTrqLimit , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartVel ( unsigned int numCommands , VelCommand * pVelCommand )
```

```cpp
WMX3APIFUNC StartVel ( unsigned int numCommands , TimedVelCommand * pTimedVelCommand )
```

```cpp
WMX3APIFUNC StartVel ( unsigned int numCommands , TriggerVelCommand * pVelCommand )
```

```cpp
WMX3APIFUNC StartVel ( unsigned int numCommands , TriggerTimedVelCommand * pTimedVelCommand )
```

```cpp
WMX3APIFUNC StartVel ( unsigned int numCommands , VelCommand * pVelCommand , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartVel ( unsigned int numCommands , TimedVelCommand * pTimedVelCommand , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartVel ( unsigned int numCommands , VelCommand * pVelCommand , double * pMaxTrqLimit )
```

```cpp
WMX3APIFUNC StartVel ( unsigned int numCommands , TimedVelCommand * pTimedVelCommand , double * pMaxTrqLimit )
```

```cpp
WMX3APIFUNC StartVel ( unsigned int numCommands , TriggerVelCommand * pVelCommand , double * pMaxTrqLimit )
```

```cpp
WMX3APIFUNC StartVel ( unsigned int numCommands , TriggerTimedVelCommand * pTimedVelCommand , double * pMaxTrqLimit )
```

```cpp
WMX3APIFUNC StartVel ( unsigned int numCommands , VelCommand * pVelCommand , double * pMaxTrqLimit , TriggerEvents * pTriggerEvents )
```

```cpp
WMX3APIFUNC StartVel ( unsigned int numCommands , TimedVelCommand * pTimedVelCommand , double * pMaxTrqLimit , TriggerEvents * pTriggerEvents )
```

## Overload 1

```cpp
WMX3APIFUNC StartVel ( TimedVelCommand * pTimedVelCommand )
```

Source: classwmx3_api_1_1_velocity.html#af3cee900465eec7db2505f393fd381f1

Start a timed velocity command.

Parameters [in] pTimedVelCommand A pointer to an object of the TimedVelCommand class that contains the timed velocity command parameters.

Remarks

This function can only command axes in the Velocity command mode. For additional information, see SetAxisCommandMode .

This function will command the specified axis to accelerate to the specified velocity, and then continue moving at the specified velocity for the specified amount of time, and then decelerate to a stop.

The acceleration determines the rate at which the speed of the axis will increase, regardless of the direction of the motion command. This value must be positive or 0.

If the acceleration time is set to 0, the axis will change to the target velocity in one cycle, ignoring the specified acceleration or deceleration. This special method of specifying the acceleration is only available for this function, and
not for other functions that take an acceleration argument.

The deceleration determines the rate at which the speed of the axis will decrease, regardless of the direction of the motion command. This includes the deceleration rate of the axis when the axis stops after the run time elapses. Also, if
the axis is stopped using the Stop API function, it will stop using the deceleration that was specified when calling this function. This value must be positive or 0.

If the deceleration time is set to 0, the axis will stop in one cycle when the run time elapses, or when the Stop API function is called. This special method of specifying the deceleration is only available for this function, and not for
other functions that take a deceleration argument.

Only the following ProfileType s are supported by this function. Specifying any other ProfileType will cause this function to return an error.

TimeAccTrapezoidal TimeAccSCurve TimeAccJerkRatio TimeAccParabolic TimeAccSin TimeAccAdvancedS

An axis that is already executing a velocity command can be given a new override velocity command using this function.

## Overload 2

```cpp
WMX3APIFUNC StartVel ( TimedVelCommand * pTimedVelCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_velocity.html#a11dfc34be17e09827fe2cc72cabdfe63

Start a triggered timed velocity command with multiple trigger events.

Parameters [in] pTimedVelCommand A pointer to an object of the TimedVelCommand class that contains the timed velocity command parameters. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger
events.

Remarks

This function can only command axes in the Velocity command mode. For additional information, see SetAxisCommandMode .

This function will command the specified axis to accelerate to the specified velocity, and then continue moving at the specified velocity for the specified amount of time, and then decelerate to a stop.

The acceleration determines the rate at which the speed of the axis will increase, regardless of the direction of the motion command. This value must be positive or 0.

If the acceleration time is set to 0, the axis will change to the target velocity in one cycle, ignoring the specified acceleration or deceleration. This special method of specifying the acceleration is only available for this function, and
not for other functions that take an acceleration argument.

The deceleration determines the rate at which the speed of the axis will decrease, regardless of the direction of the motion command. This includes the deceleration rate of the axis when the axis stops after the run time elapses. Also, if
the axis is stopped using the Stop API function, it will stop using the deceleration that was specified when calling this function. This value must be positive or 0.

If the deceleration time is set to 0, the axis will stop in one cycle when the run time elapses, or when the Stop API function is called. This special method of specifying the deceleration is only available for this function, and not for
other functions that take a deceleration argument.

Only the following ProfileType s are supported by this function. Specifying any other ProfileType will cause this function to return an error.

TimeAccTrapezoidal TimeAccSCurve TimeAccJerkRatio TimeAccParabolic TimeAccSin TimeAccAdvancedS

An axis that is already executing a velocity command can be given a new override velocity command using this function.

The motion will begin when the specified multi-event trigger condition is satisfied.

See also Trigger Events

## Overload 3

```cpp
WMX3APIFUNC StartVel ( TimedVelCommand * pTimedVelCommand , double maxTrqLimit )
```

Source: classwmx3_api_1_1_velocity.html#ad5437cfa5e032a9d581d5fb454b2833f

Start a timed velocity command and set the maximum torque limit.

Parameters [in] pTimedVelCommand A pointer to an object of the TimedVelCommand class that contains the timed velocity command parameters. [in] maxTrqLimit The maximum torque limit to apply.

Remarks

This function is an overloaded function of StartVel that also sets the Max Trq Limit parameter. The Max Trq Limit will be fixed to the specified value while this velocity command executes. After the velocity command is stopped or
overridden, the Max Trq Limit will remain at the specified value until modified by another function.

## Overload 4

```cpp
WMX3APIFUNC StartVel ( TimedVelCommand * pTimedVelCommand , double maxTrqLimit , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_velocity.html#a2d98fdf4b71801e49ba353332c442330

Start a triggered timed velocity command with multiple trigger events and set the maximum torque limit.

Parameters [in] pTimedVelCommand A pointer to an object of the TimedVelCommand class that contains the timed velocity command parameters. [in] maxTrqLimit The maximum torque limit to apply. [in] pTriggerEvents A pointer to an object of the
TriggerEvents class that contains the trigger events.

Remarks

This function is an overloaded function of StartVel that also sets the Max Trq Limit parameter. The Max Trq Limit will be fixed to the specified value while this velocity command executes. After the velocity command is stopped or
overridden, the Max Trq Limit will remain at the specified value until modified by another function.

## Overload 5

```cpp
WMX3APIFUNC StartVel ( TriggerTimedVelCommand * pTimedVelCommand )
```

Source: classwmx3_api_1_1_velocity.html#a471369fe2a2aea41f46348f51c708add

Start a triggered timed velocity command.

Parameters [in] pTimedVelCommand A pointer to an object of the TriggerTimedVelCommand class that contains the triggered timed velocity command parameters.

Remarks

This function can only command axes in the Velocity command mode. For additional information, see SetAxisCommandMode .

This function will command the specified axis to accelerate to the specified velocity, and then continue moving at the specified velocity for the specified amount of time, and then decelerate to a stop.

The acceleration determines the rate at which the speed of the axis will increase, regardless of the direction of the motion command. This value must be positive or 0.

If the acceleration time is set to 0, the axis will change to the target velocity in one cycle, ignoring the specified acceleration or deceleration. This special method of specifying the acceleration is only available for this function, and
not for other functions that take an acceleration argument.

The deceleration determines the rate at which the speed of the axis will decrease, regardless of the direction of the motion command. This includes the deceleration rate of the axis when the axis stops after the run time elapses. Also, if
the axis is stopped using the Stop API function, it will stop using the deceleration that was specified when calling this function. This value must be positive or 0.

If the deceleration time is set to 0, the axis will stop in one cycle when the run time elapses, or when the Stop API function is called. This special method of specifying the deceleration is only available for this function, and not for
other functions that take a deceleration argument.

Only the following ProfileType s are supported by this function. Specifying any other ProfileType will cause this function to return an error.

TimeAccTrapezoidal TimeAccSCurve TimeAccJerkRatio TimeAccParabolic TimeAccSin TimeAccAdvancedS

An axis that is already executing a velocity command can be given a new override velocity command using this function.

The motion will begin when the specified trigger condition is satisfied.

See also Trigger Motion

## Overload 6

```cpp
WMX3APIFUNC StartVel ( TriggerTimedVelCommand * pTimedVelCommand , double maxTrqLimit )
```

Source: classwmx3_api_1_1_velocity.html#ad16aef0bedab0c5e65cf6d64a06293ac

Start a triggered timed velocity command and set the maximum torque limit.

Parameters [in] pTimedVelCommand A pointer to an object of the TriggerTimedVelCommand class that contains the triggered timed velocity command parameters. [in] maxTrqLimit The maximum torque limit to apply.

Remarks

This function is an overloaded function of StartVel that also sets the Max Trq Limit parameter. The Max Trq Limit will be fixed to the specified value while this velocity command executes. After the velocity command is stopped or
overridden, the Max Trq Limit will remain at the specified value until modified by another function.

## Overload 7

```cpp
WMX3APIFUNC StartVel ( TriggerVelCommand * pVelCommand )
```

Source: classwmx3_api_1_1_velocity.html#adbc587eec21f52b2e3d41a269a2745ef

Start a triggered velocity command.

Parameters [in] pVelCommand A pointer to an object of the TriggerVelCommand class that contains the triggered velocity command parameters.

Remarks

This function can only command axes in the Velocity command mode. For additional information, see SetAxisCommandMode .

This function will command the specified axis to accelerate or decelerate to the specified velocity, and then continue moving at the specified velocity. The target velocity may be positive or negative. The axis will move in the reverse
direction if the velocity is negative.

The acceleration determines the rate at which the speed of the axis will increase, regardless of the direction of the motion command. This value must be positive or 0.

If the acceleration (or acceleration time for the TimeAccTrapezoidal , TimeAccSCurve , TimeAccJerkRatio , TimeAccParabolic , TimeAccSin , TimeAccAdvancedS , or ParabolicVelocity profile types) is set to 0, the axis will change to the target
velocity in one cycle, ignoring the specified acceleration or deceleration. This special method of specifying the acceleration is only available for this function, and not for other functions that take an acceleration argument.

The deceleration determines the rate at which the speed of the axis will decrease, regardless of the direction of the motion command. If the axis is stopped using the Stop API function, it will stop using the deceleration that was specified
when calling this function. This value must be positive or 0.

If the deceleration (or deceleration time for the TimeAccTrapezoidal , TimeAccSCurve , TimeAccJerkRatio , TimeAccParabolic , TimeAccSin , or TimeAccAdvancedS profile types) is set to 0, the axis will stop in one cycle when the Stop API
function is called. This special method of specifying the deceleration is only available for this function, and not for other functions that take a deceleration argument.

An axis that is already executing a velocity command can be given a new override velocity command using this function.

The motion will begin when the specified trigger condition is satisfied.

See also Trigger Motion

## Overload 8

```cpp
WMX3APIFUNC StartVel ( TriggerVelCommand * pVelCommand , double maxTrqLimit )
```

Source: classwmx3_api_1_1_velocity.html#ad8a5ae512cac7a55ef6135754f098a35

Start a triggered velocity command and set the maximum torque limit.

Parameters [in] pVelCommand A pointer to an object of the TriggerVelCommand class that contains the triggered velocity command parameters. [in] maxTrqLimit The maximum torque limit to apply.

Remarks

This function is an overloaded function of StartVel that also sets the Max Trq Limit parameter. The Max Trq Limit will be fixed to the specified value while this velocity command executes. After the velocity command is stopped or
overridden, the Max Trq Limit will remain at the specified value until modified by another function.

## Overload 9

```cpp
WMX3APIFUNC StartVel ( VelCommand * pVelCommand )
```

Source: classwmx3_api_1_1_velocity.html#ad6d050212f26fea9e3cfccce1eca3311

Start a velocity command.

Parameters [in] pVelCommand A pointer to an object of the VelCommand class that contains the velocity command parameters.

Remarks

This function can only command axes in the Velocity command mode. For additional information, see SetAxisCommandMode .

This function will command the specified axis to accelerate or decelerate to the specified velocity, and then continue moving at the specified velocity. The target velocity may be positive or negative. The axis will move in the reverse
direction if the velocity is negative.

The acceleration determines the rate at which the speed of the axis will increase, regardless of the direction of the motion command. This value must be positive or 0.

If the acceleration (or acceleration time for the TimeAccTrapezoidal , TimeAccSCurve , TimeAccJerkRatio , TimeAccParabolic , TimeAccSin , TimeAccAdvancedS , or ParabolicVelocity profile types) is set to 0, the axis will change to the target
velocity in one cycle, ignoring the specified acceleration or deceleration. This special method of specifying the acceleration is only available for this function, and not for other functions that take an acceleration argument.

The deceleration determines the rate at which the speed of the axis will decrease, regardless of the direction of the motion command. If the axis is stopped using the Stop API function, it will stop using the deceleration that was specified
when calling this function. This value must be positive or 0.

If the deceleration (or deceleration time for the TimeAccTrapezoidal , TimeAccSCurve , TimeAccJerkRatio , TimeAccParabolic , TimeAccSin , or TimeAccAdvancedS profile types) is set to 0, the axis will stop in one cycle when the Stop API
function is called. This special method of specifying the deceleration is only available for this function, and not for other functions that take a deceleration argument.

An axis that is already executing a velocity command can be given a new override velocity command using this function.

## Overload 10

```cpp
WMX3APIFUNC StartVel ( VelCommand * pVelCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_velocity.html#a9d5084dc90acdc7225545aff651bd8de

Start a triggered velocity command with multiple trigger events.

Parameters [in] pVelCommand A pointer to an object of the VelCommand class that contains the velocity command parameters. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events.

Remarks

This function can only command axes in the Velocity command mode. For additional information, see SetAxisCommandMode .

This function will command the specified axis to accelerate or decelerate to the specified velocity, and then continue moving at the specified velocity. The target velocity may be positive or negative. The axis will move in the reverse
direction if the velocity is negative.

The acceleration determines the rate at which the speed of the axis will increase, regardless of the direction of the motion command. This value must be positive or 0.

If the acceleration (or acceleration time for the TimeAccTrapezoidal , TimeAccSCurve , TimeAccJerkRatio , TimeAccParabolic , TimeAccSin , TimeAccAdvancedS , or ParabolicVelocity profile types) is set to 0, the axis will change to the target
velocity in one cycle, ignoring the specified acceleration or deceleration. This special method of specifying the acceleration is only available for this function, and not for other functions that take an acceleration argument.

The deceleration determines the rate at which the speed of the axis will decrease, regardless of the direction of the motion command. If the axis is stopped using the Stop API function, it will stop using the deceleration that was specified
when calling this function. This value must be positive or 0.

If the deceleration (or deceleration time for the TimeAccTrapezoidal , TimeAccSCurve , TimeAccJerkRatio , TimeAccParabolic , TimeAccSin , or TimeAccAdvancedS profile types) is set to 0, the axis will stop in one cycle when the Stop API
function is called. This special method of specifying the deceleration is only available for this function, and not for other functions that take a deceleration argument.

An axis that is already executing a velocity command can be given a new override velocity command using this function.

The motion will begin when the specified multi-event trigger condition is satisfied.

See also Trigger Events

## Overload 11

```cpp
WMX3APIFUNC StartVel ( VelCommand * pVelCommand , double maxTrqLimit )
```

Source: classwmx3_api_1_1_velocity.html#a241d74df93502162c97c6f68e084552c

Start a velocity command and set the maximum torque limit.

Parameters [in] pVelCommand A pointer to an object of the VelCommand class that contains the velocity command parameters. [in] maxTrqLimit The maximum torque limit to apply.

Remarks

This function is an overloaded function of StartVel that also sets the Max Trq Limit parameter. The Max Trq Limit will be fixed to the specified value while this velocity command executes. After the velocity command is stopped or
overridden, the Max Trq Limit will remain at the specified value until modified by another function.

## Overload 12

```cpp
WMX3APIFUNC StartVel ( VelCommand * pVelCommand , double maxTrqLimit , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_velocity.html#a385846e1ae284a2b6c46df7c89a06dd1

Start a triggered velocity command with multiple trigger events and set the maximum torque limit.

Parameters [in] pVelCommand A pointer to an object of the VelCommand class that contains the velocity command parameters. [in] maxTrqLimit The maximum torque limit to apply. [in] pTriggerEvents A pointer to an object of the TriggerEvents
class that contains the trigger events.

Remarks

This function is an overloaded function of StartVel that also sets the Max Trq Limit parameter. The Max Trq Limit will be fixed to the specified value while this velocity command executes. After the velocity command is stopped or
overridden, the Max Trq Limit will remain at the specified value until modified by another function.

## Overload 13

```cpp
WMX3APIFUNC StartVel ( unsigned int numCommands , TimedVelCommand * pTimedVelCommand )
```

Source: classwmx3_api_1_1_velocity.html#a3383630054087b45989af0f03f10bfa8

Start timed velocity commands for multiple axes.

Parameters [in] numCommands The number of velocity commands. Each command controls a single axis. [in] pTimedVelCommand A pointer to an array of objects of the TimedVelCommand class that contain the parameters of the timed velocity
commands. The number of elements in the array must equal numCommands.

Remarks

This function executes the StartVel API function for multiple axes.

If the specified arguments are invalid for any of the commanded axes, the motion will be canceled for all axes and the API function will return an error.

## Overload 14

```cpp
WMX3APIFUNC StartVel ( unsigned int numCommands , TimedVelCommand * pTimedVelCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_velocity.html#a4003bde3f09197970bf127af38c4bcbf

Start triggered timed velocity commands with multiple trigger events for multiple axes.

Parameters [in] numCommands The number of velocity commands. Each command controls a single axis. [in] pTimedVelCommand A pointer to an array of objects of the TimedVelCommand class that contain the parameters of the timed velocity
commands. The number of elements in the array must equal numCommands. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events. This parameter should not be an array.

Remarks

This function executes the StartVel API function for multiple axes.

If the specified arguments are invalid for any of the commanded axes, the motion will be canceled for all axes and the API function will return an error.

The motion will begin for all axes when the specified multi-event trigger condition is satisfied.

See also Trigger Events

## Overload 15

```cpp
WMX3APIFUNC StartVel ( unsigned int numCommands , TimedVelCommand * pTimedVelCommand , double * pMaxTrqLimit )
```

Source: classwmx3_api_1_1_velocity.html#abcd0a04a27e3f3871a503629ba954954

Start timed velocity commands for multiple axes and set the maximum torque limits of the commanded axes.

Parameters [in] numCommands The number of velocity commands. Each command controls a single axis. [in] pTimedVelCommand A pointer to an array of objects of the TimedVelCommand class that contain the parameters of the timed velocity
commands. The number of elements in the array must equal numCommands. [in] pMaxTrqLimit A pointer to an array of maximum torque limits to apply. Each maximum torque limit will be applied to the axis of the velocity command of the same
index.

Remarks

This function executes the StartVel API function for multiple axes.

If the specified arguments are invalid for any of the commanded axes, the motion will be canceled for all axes and the API function will return an error.

## Overload 16

```cpp
WMX3APIFUNC StartVel ( unsigned int numCommands , TimedVelCommand * pTimedVelCommand , double * pMaxTrqLimit , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_velocity.html#a7f87bdd6e37ddda5404af39af286ee03

Start triggered timed velocity commands for multiple axes with multiple trigger events and set the maximum torque limits of the commanded axes.

Parameters [in] numCommands The number of velocity commands. Each command controls a single axis. [in] pTimedVelCommand A pointer to an array of objects of the TimedVelCommand class that contain the parameters of the timed velocity
commands. The number of elements in the array must equal numCommands. [in] pMaxTrqLimit A pointer to an array of maximum torque limits to apply. Each maximum torque limit will be applied to the axis of the velocity command of the same
index. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events. This parameter should not be an array.

Remarks

This function executes the StartVel API function for multiple axes.

If the specified arguments are invalid for any of the commanded axes, the motion will be canceled for all axes and the API function will return an error.

The motion will begin for all axes when the specified multi-event trigger condition is satisfied.

See also Trigger Events

## Overload 17

```cpp
WMX3APIFUNC StartVel ( unsigned int numCommands , TriggerTimedVelCommand * pTimedVelCommand )
```

Source: classwmx3_api_1_1_velocity.html#aa21a726952be26c2bf15263c5478b399

Start triggered timed velocity commands for multiple axes.

Parameters [in] numCommands The number of velocity commands. Each command controls a single axis. [in] pTimedVelCommand A pointer to an array of objects of the TriggerTimedVelCommand class that contain the parameters of the triggered timed
velocity commands. The number of elements in the array must equal numCommands.

Remarks

This function executes the StartVel API function for multiple axes.

If the specified arguments are invalid for any of the commanded axes, the motion will be canceled for all axes and the API function will return an error.

The motion will begin for each axis when the specified trigger condition for that axis is satisfied.

See also Trigger Motion

## Overload 18

```cpp
WMX3APIFUNC StartVel ( unsigned int numCommands , TriggerTimedVelCommand * pTimedVelCommand , double * pMaxTrqLimit )
```

Source: classwmx3_api_1_1_velocity.html#aafcf729d65d56a336aed821134f64684

Start triggered timed velocity commands for multiple axes and set the maximum torque limits of the commanded axes.

Parameters [in] numCommands The number of velocity commands. Each command controls a single axis. [in] pTimedVelCommand A pointer to an array of objects of the TriggerTimedVelCommand class that contain the parameters of the triggered timed
velocity commands. The number of elements in the array must equal numCommands. [in] pMaxTrqLimit A pointer to an array of maximum torque limits to apply. Each maximum torque limit will be applied to the axis of the velocity command of the
same index.

Remarks

This function executes the StartVel API function for multiple axes.

If the specified arguments are invalid for any of the commanded axes, the motion will be canceled for all axes and the API function will return an error.

The motion will begin for each axis when the specified trigger condition for that axis is satisfied.

See also Trigger Motion

## Overload 19

```cpp
WMX3APIFUNC StartVel ( unsigned int numCommands , TriggerVelCommand * pVelCommand )
```

Source: classwmx3_api_1_1_velocity.html#aefd01f01eb0866808b99ce44afd29867

Start triggered velocity commands for multiple axes.

Parameters [in] numCommands The number of velocity commands. Each command controls a single axis. [in] pVelCommand A pointer to an array of objects of the TriggerVelCommand class that contain the parameters of the triggered velocity
commands. The number of elements in the array must equal numCommands.

Remarks

This function executes the StartVel API function for multiple axes.

If the specified arguments are invalid for any of the commanded axes, the motion will be canceled for all axes and the API function will return an error.

The motion will begin for each axis when the specified trigger condition for that axis is satisfied.

See also Trigger Motion

## Overload 20

```cpp
WMX3APIFUNC StartVel ( unsigned int numCommands , TriggerVelCommand * pVelCommand , double * pMaxTrqLimit )
```

Source: classwmx3_api_1_1_velocity.html#a33224b838f1ddfc089019a9a8659a4c2

Start triggered velocity commands for multiple axes and set the maximum torque limits of the commanded axes.

Parameters [in] numCommands The number of velocity commands. Each command controls a single axis. [in] pVelCommand A pointer to an array of objects of the TriggerVelCommand class that contain the parameters of the triggered velocity
commands. The number of elements in the array must equal numCommands. [in] pMaxTrqLimit A pointer to an array of maximum torque limits to apply. Each maximum torque limit will be applied to the axis of the velocity command of the same
index.

Remarks

This function executes the StartVel API function for multiple axes.

If the specified arguments are invalid for any of the commanded axes, the motion will be canceled for all axes and the API function will return an error.

The motion will begin for each axis when the specified trigger condition for that axis is satisfied.

See also Trigger Motion

## Overload 21

```cpp
WMX3APIFUNC StartVel ( unsigned int numCommands , VelCommand * pVelCommand )
```

Source: classwmx3_api_1_1_velocity.html#a0b76848735ec6185c08781075716424c

Start velocity commands for multiple axes.

Parameters [in] numCommands The number of velocity commands. Each command controls a single axis. [in] pVelCommand A pointer to an array of objects of the VelCommand class that contain the parameters of the velocity commands. The number of
elements in the array must equal numCommands.

Remarks

This function executes the StartVel API function for multiple axes.

If the specified arguments are invalid for any of the commanded axes, the motion will be canceled for all axes and the API function will return an error.

## Overload 22

```cpp
WMX3APIFUNC StartVel ( unsigned int numCommands , VelCommand * pVelCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_velocity.html#af9a7f8aaa33033c9523103b63c43aa22

Start triggered velocity commands with multiple trigger events for multiple axes.

Parameters [in] numCommands The number of velocity commands. Each command controls a single axis. [in] pVelCommand A pointer to an array of objects of the VelCommand class that contain the parameters of the velocity commands. The number of
elements in the array must equal numCommands. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events. This parameter should not be an array.

Remarks

This function executes the StartVel API function for multiple axes.

If the specified arguments are invalid for any of the commanded axes, the motion will be canceled for all axes and the API function will return an error.

The motion will begin for all axes when the specified multi-event trigger condition is satisfied.

See also Trigger Events

## Overload 23

```cpp
WMX3APIFUNC StartVel ( unsigned int numCommands , VelCommand * pVelCommand , double * pMaxTrqLimit )
```

Source: classwmx3_api_1_1_velocity.html#a525a988924e88e3d008f92c8010ab380

Start velocity commands for multiple axes and set the maximum torque limits of the commanded axes.

Parameters [in] numCommands The number of velocity commands. Each command controls a single axis. [in] pVelCommand A pointer to an array of objects of the VelCommand class that contain the parameters of the velocity commands. The number of
elements in the array must equal numCommands. [in] pMaxTrqLimit A pointer to an array of maximum torque limits to apply. Each maximum torque limit will be applied to the axis of the velocity command of the same index.

Remarks

This function executes the StartVel API function for multiple axes.

If the specified arguments are invalid for any of the commanded axes, the motion will be canceled for all axes and the API function will return an error.

## Overload 24

```cpp
WMX3APIFUNC StartVel ( unsigned int numCommands , VelCommand * pVelCommand , double * pMaxTrqLimit , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_velocity.html#af56288a0af2bc1f7c56cc8cf9f76d38b

Start triggered velocity commands for multiple axes with multiple trigger events and set the maximum torque limits of the commanded axes.

Parameters [in] numCommands The number of velocity commands. Each command controls a single axis. [in] pVelCommand A pointer to an array of objects of the VelCommand class that contain the parameters of the velocity commands. The number of
elements in the array must equal numCommands. [in] pMaxTrqLimit A pointer to an array of maximum torque limits to apply. Each maximum torque limit will be applied to the axis of the velocity command of the same index. [in] pTriggerEvents A
pointer to an object of the TriggerEvents class that contains the trigger events. This parameter should not be an array.

Remarks

This function executes the StartVel API function for multiple axes.

If the specified arguments are invalid for any of the commanded axes, the motion will be canceled for all axes and the API function will return an error.

The motion will begin for all axes when the specified multi-event trigger condition is satisfied.

See also Trigger Events
