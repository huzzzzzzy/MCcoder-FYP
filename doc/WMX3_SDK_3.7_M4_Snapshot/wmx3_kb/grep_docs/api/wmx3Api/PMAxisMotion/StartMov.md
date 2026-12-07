# wmx3Api::PMAxisMotion::StartMov

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::PMAxisMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::PMAxisMotion::StartMov
- StartMov
- wmx3Api::PMAxisMotion

## Signatures

```cpp
WMX3APIFUNC StartMov ( int axis , long target , bool immediately = true )
```

```cpp
WMX3APIFUNC StartMov ( int axis , long target , long maxTrqLimit , bool immediately = true )
```

```cpp
WMX3APIFUNC StartMov ( PosCommand * pPosCommand , bool immediately = true )
```

```cpp
WMX3APIFUNC StartMov ( PosCommand * pPosCommand , long maxTrqLimit , bool immediately = true )
```

```cpp
WMX3APIFUNC StartMov ( unsigned int numCommands , PosCommand * pPosCommand , bool immediately = true )
```

```cpp
WMX3APIFUNC StartMov ( unsigned int numCommands , PosCommand * pPosCommand , long * maxTrqLimits , bool immediately = true )
```

## Overload 1

```cpp
WMX3APIFUNC StartMov ( PosCommand * pPosCommand , bool immediately = true )
```

Source: classwmx3_api_1_1_p_m_axis_motion.html#a94f8215595cf3dfd75d5684dcfdad235

Start a relative position PP mode motion command.

Parameters [in] pPosCommand A pointer to an object of the PosCommand class that contains the parameters of the motion. [in] immediately An optional parameter that determines whether the position command should be executed immediately. If
this parameter is not specified or this parameter is set to TRUE, the position command will be executed immediately. If the axis is executing another position command when this function is called, it will be overridden. If this parameter is
set to FALSE, the position command will be executed after any currently executing position command finishes.

Remarks

This function moves the specified axis to the specified relative position using a motion profile that is calculated by the specified parameters.

For EtherCAT

When using EtherCAT, the relative position may be considered to be relative to the current command position or to the current target position. Which it is will depend on the servo drive and the value set for object 0x60F2. Refer to the
documentation of the servo drive for more information.

## Overload 2

```cpp
WMX3APIFUNC StartMov ( PosCommand * pPosCommand , long maxTrqLimit , bool immediately = true )
```

Source: classwmx3_api_1_1_p_m_axis_motion.html#a22d21846c612700247e1fb4c6af09a48

Start a relative position PP mode motion command.

Parameters [in] pPosCommand A pointer to an object of the PosCommand class that contains the parameters of the motion command. [in] maxTrqLimit The maximum torque limit to apply, in units of 0.1%. [in] immediately An optional parameter that
determines whether the position command should be executed immediately. If this parameter is not specified or this parameter is set to TRUE, the position command will be executed immediately. If the axis is executing another position
command when this function is called, it will be overridden. If this parameter is set to FALSE, the position command will be executed after any currently executing position command finishes.

Remarks

This function is an overloaded function of StartMov that also sets the max torque limit. After the position command is stopped or overridden, the max torque limit will remain at the specified value until modified by another function.

## Overload 3

```cpp
WMX3APIFUNC StartMov ( int axis , long target , bool immediately = true )
```

Source: classwmx3_api_1_1_p_m_axis_motion.html#aeb09a32ee74634f635b8dc6677caf64f

Start a relative position PP mode motion command.

Parameters [in] axis The axis to command. [in] target The target position. [in] immediately An optional parameter that determines whether the position command should be executed immediately. If this parameter is not specified or this
parameter is set to TRUE, the position command will be executed immediately. If the axis is executing another position command when this function is called, it will be overridden. If this parameter is set to FALSE, the position command will
be executed after any currently executing position command finishes.

Remarks

This function moves the specified axis to the specified relative position.

The velocity profile must be first set with the SetVelProfile function.

## Overload 4

```cpp
WMX3APIFUNC StartMov ( int axis , long target , long maxTrqLimit , bool immediately = true )
```

Source: classwmx3_api_1_1_p_m_axis_motion.html#afd4c8720770e637d14ed41f68378b2ee

Start a relative position PP mode motion command.

Parameters [in] axis The axis to command. [in] target The target position. [in] maxTrqLimit The maximum torque limit to apply, in units of 0.1%. [in] immediately An optional parameter that determines whether the position command should be
executed immediately. If this parameter is not specified or this parameter is set to TRUE, the position command will be executed immediately. If the axis is executing another position command when this function is called, it will be
overridden. If this parameter is set to FALSE, the position command will be executed after any currently executing position command finishes.

Remarks

This function is an overloaded function of StartMov that also sets the max torque limit. After the position command is stopped or overridden, the max torque limit will remain at the specified value until modified by another function.

The velocity profile must be first set with the SetVelProfile function.

## Overload 5

```cpp
WMX3APIFUNC StartMov ( unsigned int numCommands , PosCommand * pPosCommand , bool immediately = true )
```

Source: classwmx3_api_1_1_p_m_axis_motion.html#a139f2d41ab8dca6df98528d9681fd256

Start relative position PP mode motion commands for multiple axes.

Parameters [in] numCommands The number of position commands. Each command controls a single axis. [in] pPosCommand A pointer to an array of objects of the PosCommand class that contain the parameters of the motion commands. The number of
objects in the array must be equal to numCommands. [in] immediately An optional parameter that determines whether the position command should be executed immediately. If this parameter is not specified or this parameter is set to TRUE, the
position command will be executed immediately. If the axis is executing another position command when this function is called, it will be overridden. If this parameter is set to FALSE, the position command will be executed after any
currently executing position command finishes.

Remarks

This function executes the StartMov function for multiple axes.

## Overload 6

```cpp
WMX3APIFUNC StartMov ( unsigned int numCommands , PosCommand * pPosCommand , long * maxTrqLimits , bool immediately = true )
```

Source: classwmx3_api_1_1_p_m_axis_motion.html#ad3138053f5159dfe6e94842201f215fa

Start relative position PP mode motion commands for multiple axes.

Parameters [in] numCommands The number of position commands. Each command controls a single axis. [in] pPosCommand A pointer to an array of objects of the PosCommand class that contain the parameters of the motion commands. The number of
objects in the array must be equal to numCommands. [in] maxTrqLimits The maximum torque limits to apply, in units of 0.1%. [in] immediately An optional parameter that determines whether the position command should be executed immediately.
If this parameter is not specified or this parameter is set to TRUE, the position command will be executed immediately. If the axis is executing another position command when this function is called, it will be overridden. If this parameter
is set to FALSE, the position command will be executed after any currently executing position command finishes.

Remarks

This function is an overloaded function of StartMov that also sets the max torque limit. After the position command is stopped or overridden, the max torque limit will remain at the specified value until modified by another function.
