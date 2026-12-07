# wmx3Api::CoreMotion::ClearVibrationStatus

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::CoreMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::CoreMotion::ClearVibrationStatus
- ClearVibrationStatus
- wmx3Api::CoreMotion
- CoreMotion

## Signatures

```cpp
WMX3APIFUNC ClearVibrationStatus ( int axis )
```

```cpp
WMX3APIFUNC ClearVibrationStatus ( AxisSelection * pAxisSelection )
```

## Overload 1

```cpp
WMX3APIFUNC ClearVibrationStatus ( AxisSelection * pAxisSelection )
```

Source: classwmx3_api_1_1_core_motion.html#a89ceefbf154a0eb63f44f4045597de6d

Clear the vibration measurement statuses of multiple axes.

Parameters [in] pAxisSelection A pointer to an AxisSelection class object that specifies which axes to clear.

Remarks

This function is an overloaded function of ClearVibrationStatus that clears the vibration measurement statuses of multiple axes.

## Overload 2

```cpp
WMX3APIFUNC ClearVibrationStatus ( int axis )
```

Source: classwmx3_api_1_1_core_motion.html#a8b7c6be3e6664fcee5e07f7fca5106ff

Clear the vibration measurement statuses of an axis.

Parameters [in] axis The axis to clear.

Remarks

This function clears the Vibration Pos Min , Vibration Pos Max , Vibration Pos Average , Vibration Vel Min , Vibration Vel Max , Vibration Vel Average , Vibration Trq Min , Vibration Trq Max , and Vibration Trq Average statuses to 0.

The statuses are cleared during the next communication cycle.
