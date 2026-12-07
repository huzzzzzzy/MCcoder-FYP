# wmx3Api::PMAxisHome::Continue

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::PMAxisHome

Aliases:
- wmx3Api::PMAxisHome::Continue
- Continue
- wmx3Api::PMAxisHome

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

Source: classwmx3_api_1_1_p_m_axis_home.html#add4e4271bac4b1b975fe47e33c625e4a

Resume HM mode homing for multiple axes that have been stopped.

Parameters [in] pAxisSelection A pointer to an AxisSelection class object that specifies which axes to resume homing.

Remarks

This function is an overloaded function of Continue that resumes the stopped HM mode homing procedure for multiple axes.

## Overload 2

```cpp
WMX3APIFUNC Continue ( int axis )
```

Source: classwmx3_api_1_1_p_m_axis_home.html#a818a78114a1357d1d8056f9ece780e0c

Resume HM mode homing for an axis that has been stopped.

Parameters [in] axis The axis to resume homing.

Remarks

This function resumes the HM mode homing operation of an axis that has been stopped with the Cancel function.
