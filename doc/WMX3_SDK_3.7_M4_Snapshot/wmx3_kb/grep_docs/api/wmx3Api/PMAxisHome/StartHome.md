# wmx3Api::PMAxisHome::StartHome

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::PMAxisHome
Manual version: 3.6u1

Aliases:
- wmx3Api::PMAxisHome::StartHome
- StartHome
- wmx3Api::PMAxisHome

## Signatures

```cpp
WMX3APIFUNC StartHome ( int axis )
```

```cpp
WMX3APIFUNC StartHome ( HomeCommand * pHomeCommand )
```

```cpp
WMX3APIFUNC StartHome ( unsigned int numCommands , HomeCommand * pHomeCommand )
```

## Overload 1

```cpp
WMX3APIFUNC StartHome ( HomeCommand * pHomeCommand )
```

Source: classwmx3_api_1_1_p_m_axis_home.html#a2161afe87846887b7bbb339842b774a1

Start HM mode homing.

Parameters [in] pHomeCommand A pointer to an object of the HomeCommand class that contains the parameters of the home command.

Remarks

This function searches for the home position of the axis. The home command parameters are specified as a function argument.

For EtherCAT

When using EtherCAT, specify the homing method in HomeCommand::method . Object 0x6098 will be set to this value. Refer to the documentation of the servo drive for more information regarding the homing methods.

## Overload 2

```cpp
WMX3APIFUNC StartHome ( int axis )
```

Source: classwmx3_api_1_1_p_m_axis_home.html#ade7553a7d6b3dffe51fef36188161c69

Start HM mode homing.

Parameters [in] axis The axis to start homing.

Remarks

This function searches for the home position of the axis.

The home profile must be first set with the SetHomeProfile function.

## Overload 3

```cpp
WMX3APIFUNC StartHome ( unsigned int numCommands , HomeCommand * pHomeCommand )
```

Source: classwmx3_api_1_1_p_m_axis_home.html#ad57c61a73d66861df813d22f29610512

Start HM mode homing for multiple axes.

Parameters [in] numCommands The number of home commands. Each command controls a single axis. [in] pHomeCommand A pointer to an array of objects of the HomeCommand class that contain the parameters of the home commands. The number of
elements in the array must equal numCommands.

Remarks

This function is an overloaded function of StartHome that starts the homing procedure for multiple axes.
