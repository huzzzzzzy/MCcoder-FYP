# wmx3Api::Motion::StopSuperimpose

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::StopSuperimpose
- StopSuperimpose
- wmx3Api::Motion
- WMX3APIFUNC StopSuperimpose(int axis);
- Motion
- WMX3APIFUNC StopSuperimpose(AxisSelection *pAxisSelection);

## Signatures

```cpp
WMX3APIFUNC StopSuperimpose ( int axis )
```

```cpp
WMX3APIFUNC StopSuperimpose ( AxisSelection * pAxisSelection )
```

## Overload 1

```cpp
WMX3APIFUNC StopSuperimpose ( AxisSelection * pAxisSelection )
```

Source: classwmx3_api_1_1_motion.html#a6b0869c30d19ceb41b57ca0609e10095

Stop the superimposed motion of multiple axes.

Parameters [in] pAxisSelection A pointer to a AxisSelection class object that specifies the axes to stop.

Remarks

This command executes the StopSuperimpose function for multiple axes.

## Overload 2

```cpp
WMX3APIFUNC StopSuperimpose ( int axis )
```

Source: classwmx3_api_1_1_motion.html#a8ba99a2a25743bd0dd7c9473e5f5b957

Stop a superimposed motion.

Parameters [in] axis The axis to stop.

Remarks

This function stops the superimposed motion of an axis before it completes. The superimposed motion will decelerate to a stop using the deceleration specified for the profile of the superimposed motion. Any motion that the axis was already
executing under the superimposed motion will remain unaffected. The axis will still travel an extra distance equal to the distance traveled due to the superimposed motion before the superimposed motion is stopped.
