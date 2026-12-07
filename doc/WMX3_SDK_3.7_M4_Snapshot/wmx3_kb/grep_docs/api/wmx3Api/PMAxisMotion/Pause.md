# wmx3Api::PMAxisMotion::Pause

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::PMAxisMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::PMAxisMotion::Pause
- Pause
- wmx3Api::PMAxisMotion

## Signatures

```cpp
WMX3APIFUNC Pause ( int axis )
```

```cpp
WMX3APIFUNC Pause ( AxisSelection * pAxisSelection )
```

## Overload 1

```cpp
WMX3APIFUNC Pause ( AxisSelection * pAxisSelection )
```

Source: classwmx3_api_1_1_p_m_axis_motion.html#acac33905b1e7806cfce6637b86b71275

Pause the execution of PP mode position commands for multiple axes.

Parameters [in] pAxisSelection A pointer to a AxisSelection class object that specifies the axes to pause.

Remarks

This function executes Pause for multiple axes.

## Overload 2

```cpp
WMX3APIFUNC Pause ( int axis )
```

Source: classwmx3_api_1_1_p_m_axis_motion.html#aff6a9531e9f219416b6f6ce4601deffd

Pause the execution of a PP mode position command.

Parameters [in] axis The axis to pause.

Remarks

This function pauses the execution of a PP mode position command for one axis. The axis will decelerate to rest.

To resume the axis, call the Resume function.
