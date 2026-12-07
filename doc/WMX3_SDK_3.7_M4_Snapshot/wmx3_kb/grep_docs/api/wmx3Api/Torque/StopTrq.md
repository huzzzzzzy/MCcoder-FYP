# wmx3Api::Torque::StopTrq

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Torque
Manual version: 3.6u1

Aliases:
- wmx3Api::Torque::StopTrq
- StopTrq
- wmx3Api::Torque
- WMX3APIFUNC StopTrq(int axis);
- Torque
- WMX3APIFUNC StopTrq(AxisSelection *pAxisSelection);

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

Source: classwmx3_api_1_1_torque.html#aa8a5f293211d5df695d5d2ba92cab075

Stop torque commands for multiple axes.

Parameters [in] pAxisSelection A pointer to an AxisSelection class that specifies the axes to stop.

Remarks

This function is an overloaded function of StopTrq API function that stops torque commands for multiple axes.

If any of the commanded axes are in an invalid state, this function will return an error but the remainder of the commanded axes will be stopped. An axis is in an invalid state if the axis servo is not on, if the axis command mode is not
Torque , or if the axis is receiving or has received a new motion command to be started on the next communication cycle.

## Overload 2

```cpp
WMX3APIFUNC StopTrq ( int axis )
```

Source: classwmx3_api_1_1_torque.html#add747c376c5b2e178f2b4cd3a94d12ed

Stop a torque command.

Parameters [in] axis The axis to stop.

Remarks

This function will stop the torque command for an axis executing a torque command.

This function will only stop axes running in Torque command mode. To stop axes running in Position command mode, use the Stop function. To stop axes running in Velocity command mode, use the Stop function.

If the commanded axis is in Idle state, this function will return no error.
