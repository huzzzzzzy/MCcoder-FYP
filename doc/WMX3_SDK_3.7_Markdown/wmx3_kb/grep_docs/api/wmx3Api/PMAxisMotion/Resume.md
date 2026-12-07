# wmx3Api::PMAxisMotion::Resume

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::PMAxisMotion

Aliases:
- wmx3Api::PMAxisMotion::Resume
- Resume
- wmx3Api::PMAxisMotion

## Signatures

```cpp
WMX3APIFUNC Resume ( int axis )
```

```cpp
WMX3APIFUNC Resume ( AxisSelection * pAxisSelection )
```

## Overload 1

```cpp
WMX3APIFUNC Resume ( AxisSelection * pAxisSelection )
```

Source: classwmx3_api_1_1_p_m_axis_motion.html#af6ef1a3c3eae0a58c46eee95e9df166f

Resume the execution of paused PP mode position commands for multiple axes.

Parameters [in] pAxisSelection A pointer to a AxisSelection class object that specifies the axes to resume.

Remarks

This function executes Resume for multiple axes.

## Overload 2

```cpp
WMX3APIFUNC Resume ( int axis )
```

Source: classwmx3_api_1_1_p_m_axis_motion.html#a08b7284d2100e95c7fcf84ec81146f23

Resume the execution of a paused PP mode position command.

Parameters [in] axis The axis to resume.

Remarks

This function resumes the execution of a PP mode position command that was paused by the Pause function.
