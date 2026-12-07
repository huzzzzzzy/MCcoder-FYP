# wmx3Api::PMAxisVelocity::StartVel

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::PMAxisVelocity
Manual version: 3.6u1

Aliases:
- wmx3Api::PMAxisVelocity::StartVel
- StartVel
- wmx3Api::PMAxisVelocity

## Signatures

```cpp
WMX3APIFUNC StartVel ( int axis )
```

```cpp
WMX3APIFUNC StartVel ( int axis , long maxTrqLimit )
```

```cpp
WMX3APIFUNC StartVel ( VelCommand * pVelCommand )
```

```cpp
WMX3APIFUNC StartVel ( VelCommand * pVelCommand , long maxTrqLimit )
```

```cpp
WMX3APIFUNC StartVel ( unsigned int numCommands , VelCommand * pVelCommand )
```

```cpp
WMX3APIFUNC StartVel ( unsigned int numCommands , VelCommand * pVelCommand , long * maxTrqLimits )
```

## Overload 1

```cpp
WMX3APIFUNC StartVel ( VelCommand * pVelCommand )
```

Source: classwmx3_api_1_1_p_m_axis_velocity.html#ad6d050212f26fea9e3cfccce1eca3311

Start a PV mode velocity command.

Parameters [in] pVelCommand A pointer to an object of the VelCommand class that contains the velocity command parameters.

Remarks

This function will command the specified axis to accelerate or decelerate to the specified velocity, and then continue moving at the specified velocity. The target velocity may be positive or negative. The axis will move in the reverse
direction if the velocity is negative.

The acceleration determines the rate at which the speed of the axis will increase, regardless of the direction of motion command.

The deceleration determines the rate at which the speed of the axis will decrease, regardless of the direction of motion command.

An axis that is already executing a velocity command can be given a new override velocity command using this function.

## Overload 2

```cpp
WMX3APIFUNC StartVel ( VelCommand * pVelCommand , long maxTrqLimit )
```

Source: classwmx3_api_1_1_p_m_axis_velocity.html#ad2d5aa091c0e23fe40c5280d1fe4c8e4

Start a PV mode velocity command and set the maximum torque limit.

Parameters [in] pVelCommand A pointer to an object of the VelCommand class that contains the velocity command parameters. [in] maxTrqLimit The maximum torque limit to apply, in units of 0.1%.

Remarks

This function is an overloaded function of StartVel that also sets the max torque limit. After the velocity command is stopped or overridden, the max torque limit will remain at the specified value until modified by another function.

For EtherCAT

When using EtherCAT, this function sets the value of object 0x6072 (Max Torque Limit). To change the max torque limit, overwrite this object.

## Overload 3

```cpp
WMX3APIFUNC StartVel ( int axis )
```

Source: classwmx3_api_1_1_p_m_axis_velocity.html#af3c901cf9b08b898f810e9a4ec9100d3

Start a PV mode velocity command.

Parameters [in] axis The axis to command.

Remarks

This function will command the specified axis to accelerate or decelerate to the target velocity, and then continue moving at that velocity. The target velocity may be positive or negative. The axis will move in the reverse direction if the
velocity is negative.

The acceleration determines the rate at which the speed of the axis will increase, regardless of the direction of motion command.

The deceleration determines the rate at which the speed of the axis will decrease, regardless of the direction of motion command.

An axis that is already executing a velocity command can be given a new override velocity command using this function.

The velocity profile must be first set with the SetVelProfile function.

## Overload 4

```cpp
WMX3APIFUNC StartVel ( int axis , long maxTrqLimit )
```

Source: classwmx3_api_1_1_p_m_axis_velocity.html#a9d1084e9e05e6b9264db365ae43041af

Start a PV mode velocity command.

Parameters [in] axis The axis to command. [in] maxTrqLimit The maximum torque limit to apply, in units of 0.1%.

Remarks

This function is an overloaded function of StartVel that also sets the max torque limit. After the velocity command is stopped or overridden, the max torque limit will remain at the specified value until modified by another function.

The velocity profile must be first set with the SetVelProfile function.

## Overload 5

```cpp
WMX3APIFUNC StartVel ( unsigned int numCommands , VelCommand * pVelCommand )
```

Source: classwmx3_api_1_1_p_m_axis_velocity.html#a0b76848735ec6185c08781075716424c

Start PV mode velocity commands for multiple axes.

Parameters [in] numCommands The number of velocity commands. Each command controls a single axis. [in] pVelCommand A pointer to an array of objects of the VelCommand class that contain the parameters of the velocity commands. The number of
elements in the array must equal numCommands.

Remarks

This function executes the StartVel API function for multiple axes.

## Overload 6

```cpp
WMX3APIFUNC StartVel ( unsigned int numCommands , VelCommand * pVelCommand , long * maxTrqLimits )
```

Source: classwmx3_api_1_1_p_m_axis_velocity.html#a03cdc53144e61d751df91009b37a817c

Start PV mode velocity commands for multiple axes.

Parameters [in] numCommands The number of velocity commands. Each command controls a single axis. [in] pVelCommand A pointer to an array of objects of the VelCommand class that contain the parameters of the velocity commands. The number of
elements in the array must equal numCommands. [in] maxTrqLimits The maximum torque limits to apply, in units of 0.1%.

Remarks

This function is an overloaded function of StartVel that also sets the max torque limit. After the velocity command is stopped or overridden, the max torque limit will remain at the specified value until modified by another function.
