# wmx3Api::PMAxisControl::SetServoOn

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::PMAxisControl
Manual version: 3.6u1

Aliases:
- wmx3Api::PMAxisControl::SetServoOn
- SetServoOn
- wmx3Api::PMAxisControl

## Signatures

```cpp
WMX3APIFUNC SetServoOn ( int axis , int newStatus )
```

```cpp
WMX3APIFUNC SetServoOn ( AxisSelection * axisSel , int newStatus )
```

## Overload 1

```cpp
WMX3APIFUNC SetServoOn ( AxisSelection * axisSel , int newStatus )
```

Source: classwmx3_api_1_1_p_m_axis_control.html#ad8e3e59db2e5c8e77894d346de909f42

Turn multiple servo drives in the servo network on or off.

Parameters [in] axisSel A pointer to an AxisSelection class that specifies which axes to turn on or off. [in] newStatus 1: Turn on the servo, 0: Turn off the servo

Remarks

This function is a variation of the SetServoOn function that operates on multiple axes at the same time.

## Overload 2

```cpp
WMX3APIFUNC SetServoOn ( int axis , int newStatus )
```

Source: classwmx3_api_1_1_p_m_axis_control.html#ae1be0f391446117d353eea5cc3d92af0

Turn a servo drive in the servo network on or off.

Parameters [in] axis The axis of the servo drive to turn on or off. [in] newStatus 1: Turn on the servo, 0: Turn off the servo

Remarks

The servoOn status (obtained with GetStatus ) should be checked to verify that the axis servo has turned on or off before continuing with operations that require the servo to be on or off.
