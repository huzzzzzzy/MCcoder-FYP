# wmx3Api::PMAxisHome::Cancel

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::PMAxisHome
Manual version: 3.6u1

Aliases:
- wmx3Api::PMAxisHome::Cancel
- Cancel
- wmx3Api::PMAxisHome

## Signatures

```cpp
WMX3APIFUNC Cancel ( int axis )
```

```cpp
WMX3APIFUNC Cancel ( AxisSelection * pAxisSelection )
```

## Overload 1

```cpp
WMX3APIFUNC Cancel ( AxisSelection * pAxisSelection )
```

Source: classwmx3_api_1_1_p_m_axis_home.html#a68d99391d696a68b0d4133166c1ce800

Stop HM mode homing for multiple axes.

Parameters [in] pAxisSelection A pointer to an AxisSelection class object that specifies which axes to stop homing.

Remarks

This function is an overloaded function of Cancel that stops the HM mode homing procedure for multiple axes.

## Overload 2

```cpp
WMX3APIFUNC Cancel ( int axis )
```

Source: classwmx3_api_1_1_p_m_axis_home.html#a3a530d5ee6aa24ec12c75ee47b9d7f47

Stop HM mode homing.

Parameters [in] axis The axis to stop homing.

Remarks

This function stops the HM mode homing operation that has been started with the StartHome function.

For EtherCAT

This function sends a halt signal to the servo. PP, HM, PV, and TQ mode motion will be halted.
