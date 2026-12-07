# wmx3Api::PMAxisControl::ClearAmpAlarm

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::PMAxisControl
Manual version: 3.6u1

Aliases:
- wmx3Api::PMAxisControl::ClearAmpAlarm
- ClearAmpAlarm
- wmx3Api::PMAxisControl

## Signatures

```cpp
WMX3APIFUNC ClearAmpAlarm ( int axis )
```

```cpp
WMX3APIFUNC ClearAmpAlarm ( AxisSelection * axisSel )
```

## Overload 1

```cpp
WMX3APIFUNC ClearAmpAlarm ( AxisSelection * axisSel )
```

Source: classwmx3_api_1_1_p_m_axis_control.html#ad7e9212a0a2d5922a534a95385a874eb

Clear the servo drive amp alarms on multiple axes.

Parameters [in] axisSel A pointer to an AxisSelection class that specifies which axes to clear the amp alarm.

Remarks

This function is a variation of the ClearAmpAlarm function that operates on multiple axes at the same time.

## Overload 2

```cpp
WMX3APIFUNC ClearAmpAlarm ( int axis )
```

Source: classwmx3_api_1_1_p_m_axis_control.html#ab212313efbccbd4361efecbfff6e2ecb

Clear the servo drive amp alarm on the specified axis.

Parameters [in] axis The axis to clear the amp alarm.

Remarks

The ampAlarm status (obtained with GetStatus ) can be checked to verify whether the amp alarm has been cleared.
