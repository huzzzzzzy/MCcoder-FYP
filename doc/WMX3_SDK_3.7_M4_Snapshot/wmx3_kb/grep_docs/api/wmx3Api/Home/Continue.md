# wmx3Api::Home::Continue

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Home
Manual version: 3.6u1

Aliases:
- wmx3Api::Home::Continue
- Continue
- wmx3Api::Home
- WMX3APIFUNC Continue(int axis);
- Home
- WMX3APIFUNC Continue(AxisSelection *pAxisSelection);

## Signatures

```cpp
WMX3APIFUNC Continue ( int axis )
```

```cpp
WMX3APIFUNC Continue ( AxisSelection * pAxisSelection )
```

## Overload 1

```cpp
WMX3APIFUNC Continue ( AxisSelection * pAxisSelection )
```

Source: classwmx3_api_1_1_home.html#add4e4271bac4b1b975fe47e33c625e4a

Continue homing multiple axes that have been paused during the homing operation.

Parameters [in] pAxisSelection A pointer to an AxisSelection class object that specifies which axes to continue homing.

Remarks

This function is an overloaded function of Continue that continues the paused homing procedure for multiple axes.

This function will return an error if any of the specified axes are not paused while homing.

## Overload 2

```cpp
WMX3APIFUNC Continue ( int axis )
```

Source: classwmx3_api_1_1_home.html#a818a78114a1357d1d8056f9ece780e0c

Continue homing an axis that has been paused during the homing operation.

Parameters [in] axis The axis to continue homing.

Remarks

This function continues the homing operation of an axis that has been paused during homing. An axis will pause during homing only if the Pause Mode parameter is set to TRUE for that axis. See Homing for information regarding the points at
which pauses are inserted for each home type.

Pause mode can be useful when experimenting with the homing routine. Pause mode is typically not used in deployed applications.

This function will return an error if the specified axis is not paused while homing.
