# wmx3Api::PMAxisTorque::StopTrq

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::PMAxisTorque
Manual version: 3.6u1

Aliases:
- wmx3Api::PMAxisTorque::StopTrq
- StopTrq
- wmx3Api::PMAxisTorque

## Signatures

```cpp
WMX3APIFUNC StopTrq ( int axis )
```

```cpp
WMX3APIFUNC StopTrq ( AxisSelection * pAxisSelection )
```

## Overload 1

```cpp
WMX3APIFUNC StopTrq ( AxisSelection * pAxisSelection )
```

Source: classwmx3_api_1_1_p_m_axis_torque.html#aa8a5f293211d5df695d5d2ba92cab075

Stop TQ mode torque commands for multiple axes.

Parameters [in] pAxisSelection A pointer to an AxisSelection class that specifies the axes to stop.

Remarks

This function is an overloaded function of StopTrq API function that stops TQ mode torque commands for multiple axes.

## Overload 2

```cpp
WMX3APIFUNC StopTrq ( int axis )
```

Source: classwmx3_api_1_1_p_m_axis_torque.html#add747c376c5b2e178f2b4cd3a94d12ed

Stop a TQ mode torque command.

Parameters [in] axis The axis to stop.

Remarks

This function will stop the torque command for an axis executing a TQ mode torque command.

For EtherCAT

This function sends a halt signal to the servo. PP, HM, PV, and TQ mode motion will be halted.
