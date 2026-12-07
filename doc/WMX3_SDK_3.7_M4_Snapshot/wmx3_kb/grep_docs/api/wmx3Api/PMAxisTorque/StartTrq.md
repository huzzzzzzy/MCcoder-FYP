# wmx3Api::PMAxisTorque::StartTrq

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::PMAxisTorque
Manual version: 3.6u1

Aliases:
- wmx3Api::PMAxisTorque::StartTrq
- StartTrq
- wmx3Api::PMAxisTorque

## Signatures

```cpp
WMX3APIFUNC StartTrq ( int axis )
```

```cpp
WMX3APIFUNC StartTrq ( int axis , long maxMotorSpeed )
```

```cpp
WMX3APIFUNC StartTrq ( TrqCommand * pTrqCommand )
```

```cpp
WMX3APIFUNC StartTrq ( TrqCommand * pTrqCommand , long maxMotorSpeed )
```

```cpp
WMX3APIFUNC StartTrq ( unsigned int numCommands , TrqCommand * pTrqCommand )
```

```cpp
WMX3APIFUNC StartTrq ( unsigned int numCommands , TrqCommand * pTrqCommand , long * maxMotorSpeeds )
```

## Overload 1

```cpp
WMX3APIFUNC StartTrq ( TrqCommand * pTrqCommand )
```

Source: classwmx3_api_1_1_p_m_axis_torque.html#a3048421dae2b1a70fae40bd16e926cda

Start a TQ mode torque command.

Parameters [in] pTrqCommand A pointer to an object of the TrqCommand class that contains the parameters of the torque command.

Remarks

This function will start a torque command. The axis will apply a constant torque in the specified direction. Depending on the load on the axis, the axis may move during a torque command.

## Overload 2

```cpp
WMX3APIFUNC StartTrq ( TrqCommand * pTrqCommand , long maxMotorSpeed )
```

Source: classwmx3_api_1_1_p_m_axis_torque.html#a0fd6fa7836a510192f496e1f95f1c21d

Start a TQ mode torque command and set the maximum motor speed.

Parameters [in] pTrqCommand A pointer to an object of the TrqCommand class that contains the parameters of the torque command. [in] maxMotorSpeed The maximum motor speed to apply, in units of rpm.

Remarks

This function is an overloaded function of StartTrq that also sets the max motor speed. After the torque command is stopped or overridden, the max motor speed will remain at the specified value until modified by another function.

For EtherCAT

When using EtherCAT, this function sets the value of object 0x6080 (Max Motor Speed). To change the max motor speed, overwrite this object.

## Overload 3

```cpp
WMX3APIFUNC StartTrq ( int axis )
```

Source: classwmx3_api_1_1_p_m_axis_torque.html#a8631197a36dbadcf82c61838b8985911

Start a TQ mode torque command.

Parameters [in] axis The axis to command.

Remarks

This function will start a torque command. The axis will apply a constant torque in the direction of the torque. Depending on the load on the axis, the axis may move during a torque command.

The torque profile must be first set with the SetTrqProfile function.

## Overload 4

```cpp
WMX3APIFUNC StartTrq ( int axis , long maxMotorSpeed )
```

Source: classwmx3_api_1_1_p_m_axis_torque.html#afca9e8161242a6bc46991d5cfa5d917b

Start a TQ mode torque command.

Parameters [in] axis The axis to command. [in] maxMotorSpeed The maximum motor speed to apply, in units of rpm.

Remarks

This function is an overloaded function of StartTrq that also sets the max motor speed. After the torque command is stopped or overridden, the max motor speed will remain at the specified value until modified by another function.

The torque profile must be first set with the SetTrqProfile function.

## Overload 5

```cpp
WMX3APIFUNC StartTrq ( unsigned int numCommands , TrqCommand * pTrqCommand )
```

Source: classwmx3_api_1_1_p_m_axis_torque.html#a9a21adffa61b339d766267695c121b5b

Start TQ mode torque commands for multiple axes.

Parameters [in] numCommands The number of torque commands. Each command controls a single axis. [in] pTrqCommand A pointer to an array of objects of the TrqCommand class that contain the parameters of the torque commands. The number of
elements in the array must equal numCommands.

Remarks

This function executes the StartTrq API function for multiple axes.

## Overload 6

```cpp
WMX3APIFUNC StartTrq ( unsigned int numCommands , TrqCommand * pTrqCommand , long * maxMotorSpeeds )
```

Source: classwmx3_api_1_1_p_m_axis_torque.html#ae04d91d637fbb038998e740a5fba0c3a

Start TQ mode torque commands for multiple axes.

Parameters [in] numCommands The number of torque commands. Each command controls a single axis. [in] pTrqCommand A pointer to an array of objects of the TrqCommand class that contain the parameters of the torque commands. The number of
elements in the array must equal numCommands. [in] maxMotorSpeeds The maximum motor speeds to apply, in units of rpm.

Remarks

This function is an overloaded function of StartTrq that also sets the max motor speed. After the torque command is stopped or overridden, the max motor speed will remain at the specified value until modified by another function.
