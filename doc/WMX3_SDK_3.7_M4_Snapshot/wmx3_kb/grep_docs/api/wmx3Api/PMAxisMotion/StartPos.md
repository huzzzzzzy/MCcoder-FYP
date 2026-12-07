# wmx3Api::PMAxisMotion::StartPos

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::PMAxisMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::PMAxisMotion::StartPos
- StartPos
- wmx3Api::PMAxisMotion

## Signatures

```cpp
WMX3APIFUNC StartPos ( int axis , long target , bool immediately = true )
```

```cpp
WMX3APIFUNC StartPos ( int axis , long target , long maxTrqLimit , bool immediately = true )
```

```cpp
WMX3APIFUNC StartPos ( PosCommand * pPosCommand , bool immediately = true )
```

```cpp
WMX3APIFUNC StartPos ( PosCommand * pPosCommand , long maxTrqLimit , bool immediately = true )
```

```cpp
WMX3APIFUNC StartPos ( unsigned int numCommands , PosCommand * pPosCommand , bool immediately = true )
```

```cpp
WMX3APIFUNC StartPos ( unsigned int numCommands , PosCommand * pPosCommand , long * maxTrqLimits , bool immediately = true )
```

## Overload 1

```cpp
WMX3APIFUNC StartPos ( PosCommand * pPosCommand , bool immediately = true )
```

Source: classwmx3_api_1_1_p_m_axis_motion.html#a71e6b29b1743d2f653d0f99616f26f1d

Start an absolute position PP mode motion command.

Parameters [in] pPosCommand A pointer to an object of the PosCommand class that contains the parameters of the motion command. [in] immediately An optional parameter that determines whether the position command should be executed
immediately. If this parameter is not specified or this parameter is set to TRUE, the position command will be executed immediately. If the axis is executing another position command when this function is called, it will be overridden. If
this parameter is set to FALSE, the position command will be executed after any currently executing position command finishes.

Remarks

This function moves the specified axis to the specified absolute position using a motion profile that is calculated by the specified parameters.

## Overload 2

```cpp
WMX3APIFUNC StartPos ( PosCommand * pPosCommand , long maxTrqLimit , bool immediately = true )
```

Source: classwmx3_api_1_1_p_m_axis_motion.html#a8baf4fd642a664149b4ef7b8557a6367

Start an absolute position PP mode motion command.

Parameters [in] pPosCommand A pointer to an object of the PosCommand class that contains the parameters of the motion command. [in] maxTrqLimit The maximum torque limit to apply, in units of 0.1%. [in] immediately An optional parameter that
determines whether the position command should be executed immediately. If this parameter is not specified or this parameter is set to TRUE, the position command will be executed immediately. If the axis is executing another position
command when this function is called, it will be overridden. If this parameter is set to FALSE, the position command will be executed after any currently executing position command finishes.

Remarks

This function is an overloaded function of StartPos that also sets the max torque limit. After the position command is stopped or overridden, the max torque limit will remain at the specified value until modified by another function.

## Overload 3

```cpp
WMX3APIFUNC StartPos ( int axis , long target , bool immediately = true )
```

Source: classwmx3_api_1_1_p_m_axis_motion.html#a40449d72db68eea7183a73db29ba49af

Start an absolute position PP mode motion command.

Parameters [in] axis The axis to command. [in] target The target position. [in] immediately An optional parameter that determines whether the position command should be executed immediately. If this parameter is not specified or this
parameter is set to TRUE, the position command will be executed immediately. If the axis is executing another position command when this function is called, it will be overridden. If this parameter is set to FALSE, the position command will
be executed after any currently executing position command finishes.

Remarks

This function moves the specified axis to the specified absolute position.

The velocity profile must be first set with the SetVelProfile function.

## Overload 4

```cpp
WMX3APIFUNC StartPos ( int axis , long target , long maxTrqLimit , bool immediately = true )
```

Source: classwmx3_api_1_1_p_m_axis_motion.html#afc44b8bbdf3ccb23c74b4a00370fbbda

Start an absolute position PP mode motion command.

Parameters [in] axis The axis to command. [in] target The target position. [in] maxTrqLimit The maximum torque limit to apply, in units of 0.1%. [in] immediately An optional parameter that determines whether the position command should be
executed immediately. If this parameter is not specified or this parameter is set to TRUE, the position command will be executed immediately. If the axis is executing another position command when this function is called, it will be
overridden. If this parameter is set to FALSE, the position command will be executed after any currently executing position command finishes.

Remarks

This function is an overloaded function of StartPos that also sets the max torque limit. After the position command is stopped or overridden, the max torque limit will remain at the specified value until modified by another function.

The velocity profile must be first set with the SetVelProfile function.

## Overload 5

```cpp
WMX3APIFUNC StartPos ( unsigned int numCommands , PosCommand * pPosCommand , bool immediately = true )
```

Source: classwmx3_api_1_1_p_m_axis_motion.html#a990443fdb1aa3b4783a7ccf6307ad5fb

Start absolute position PP mode motion commands for multiple axes.

Parameters [in] numCommands The number of position commands. Each command controls a single axis. [in] pPosCommand A pointer to an array of objects of the PosCommand class that contain the parameters of the motion commands. The number of
objects in the array must be equal to numCommands. [in] immediately An optional parameter that determines whether the position command should be executed immediately. If this parameter is not specified or this parameter is set to TRUE, the
position command will be executed immediately. If the axis is executing another position command when this function is called, it will be overridden. If this parameter is set to FALSE, the position command will be executed after any
currently executing position command finishes.

Remarks

This function executes the StartPos function for multiple axes.

## Overload 6

```cpp
WMX3APIFUNC StartPos ( unsigned int numCommands , PosCommand * pPosCommand , long * maxTrqLimits , bool immediately = true )
```

Source: classwmx3_api_1_1_p_m_axis_motion.html#af666a9bfdd5aaee9c6c196d25cf49764

Start absolute position PP mode motion commands for multiple axes.

Parameters [in] numCommands The number of position commands. Each command controls a single axis. [in] pPosCommand A pointer to an array of objects of the PosCommand class that contain the parameters of the motion commands. The number of
objects in the array must be equal to numCommands. [in] maxTrqLimits The maximum torque limits to apply, in units of 0.1%. [in] immediately An optional parameter that determines whether the position command should be executed immediately.
If this parameter is not specified or this parameter is set to TRUE, the position command will be executed immediately. If the axis is executing another position command when this function is called, it will be overridden. If this parameter
is set to FALSE, the position command will be executed after any currently executing position command finishes.

Remarks

This function is an overloaded function of StartPos that also sets the max torque limit. After the position command is stopped or overridden, the max torque limit will remain at the specified value until modified by another function.
