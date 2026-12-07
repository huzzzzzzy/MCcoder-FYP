# wmx3Api::Motion::Resume

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::Resume
- Resume
- wmx3Api::Motion
- WMX3APIFUNC Resume(int axis);
- Motion
- WMX3APIFUNC Resume(AxisSelection *pAxisSelection);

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

Source: classwmx3_api_1_1_motion.html#af6ef1a3c3eae0a58c46eee95e9df166f

Resume the execution of a paused position command or interpolation command for multiple axes.

Parameters [in] pAxisSelection A pointer to a AxisSelection class object that specifies the axes to resume.

Remarks

This function executes Resume for multiple axes.

All specified axes must be paused by the Pause function. If one or more specified axes are not paused, then the function will return an error.

## Overload 2

```cpp
WMX3APIFUNC Resume ( int axis )
```

Source: classwmx3_api_1_1_motion.html#a08b7284d2100e95c7fcf84ec81146f23

Resume the execution of a paused position command or interpolation command.

Parameters [in] axis The axis to resume.

Remarks

This function resumes the execution of a position command or interpolation command that was paused by the Pause function.

For interpolation commands, all interpolating axes will resume motion. Only one of the interpolating axes needs to be specified to this function.
