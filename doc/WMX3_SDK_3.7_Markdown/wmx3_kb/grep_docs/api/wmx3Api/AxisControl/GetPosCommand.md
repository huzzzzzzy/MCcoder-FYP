# wmx3Api::AxisControl::GetPosCommand

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::AxisControl

Aliases:
- wmx3Api::AxisControl::GetPosCommand
- GetPosCommand
- wmx3Api::AxisControl
- WMX3APIFUNC GetPosCommand(int axis, double *pPosition);
- AxisControl

## Signatures

```cpp
WMX3APIFUNC GetPosCommand ( int axis , double * pPosition )
```

## Documentation

```cpp
WMX3APIFUNC GetPosCommand ( int axis , double * pPosition )
```

Source: classwmx3_api_1_1_axis_control.html#abdc72c6dddc341f267d683586b307935

Get the current cycle position command of the axis.

Parameters [in] axis The axis to get the position command. [out] pPosition A pointer that will contain the position command.

Remarks

This function obtains the current cycle position command of an axis. This value is identical to the Pos Cmd status obtained with the GetStatus function.
