# wmx3Api::Home::Cancel

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Home
Manual version: 3.6u1

Aliases:
- wmx3Api::Home::Cancel
- Cancel
- wmx3Api::Home
- WMX3APIFUNC Cancel(int axis);
- Home
- WMX3APIFUNC Cancel(AxisSelection *pAxisSelection);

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

Source: classwmx3_api_1_1_home.html#a68d99391d696a68b0d4133166c1ce800

Cancel the homing procedure for multiple axes that have been paused during homing operation.

Parameters [in] pAxisSelection A pointer to an AxisSelection class object that specifies which axes to cancel homing.

Remarks

This function is an overloaded function of Cancel that cancels the paused homing procedure for multiple axes.

This function will return an error if any of the specified axes are not paused while homing.

## Overload 2

```cpp
WMX3APIFUNC Cancel ( int axis )
```

Source: classwmx3_api_1_1_home.html#a3a530d5ee6aa24ec12c75ee47b9d7f47

Cancel the homing operation for an axis that has been paused during homing operation.

Parameters [in] axis The axis to cancel homing.

Remarks

This function cancels the homing operation of an axis that has been paused during homing. See Continue for additional information regarding pause mode in homing.

This function will return an error if the specified axis is not paused while homing.
