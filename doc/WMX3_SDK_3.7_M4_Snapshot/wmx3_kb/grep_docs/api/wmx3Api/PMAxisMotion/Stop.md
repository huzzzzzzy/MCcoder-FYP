# wmx3Api::PMAxisMotion::Stop

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::PMAxisMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::PMAxisMotion::Stop
- Stop
- wmx3Api::PMAxisMotion

## Signatures

```cpp
WMX3APIFUNC Stop ( int axis )
```

```cpp
WMX3APIFUNC Stop ( AxisSelection * pAxisSelection )
```

## Overload 1

```cpp
WMX3APIFUNC Stop ( AxisSelection * pAxisSelection )
```

Source: classwmx3_api_1_1_p_m_axis_motion.html#a72f2d9eb54f6e17d404038e5223ee358

Stop the motion of multiple axes executing PP mode position commands.

Parameters [in] pAxisSelection A pointer to a AxisSelection class object that specifies the axes to stop.

This function executes the Stop function for multiple axes.

If any of the commanded axes are in an invalid state, this function will return an error and none of the commanded axes will be stopped. An axis is in an invalid state if the axis servo is not on, the axis is offline, or if the axis does
not support PP mode.

## Overload 2

```cpp
WMX3APIFUNC Stop ( int axis )
```

Source: classwmx3_api_1_1_p_m_axis_motion.html#a5f1104dad986ac278deaf35d50be6a68

Stop the motion of an axis executing a PP mode position command.

Parameters [in] axis The axis to stop.

Remarks

This function stops the motion of an axis that is executing a PP mode position command.

For EtherCAT

This function sends a halt signal to the servo. PP, HM, PV, and TQ mode motion will be halted.
