# wmx3Api::PMAxisControl::GetPosCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::PMAxisControl
Manual version: 3.6u1

Aliases:
- wmx3Api::PMAxisControl::GetPosCommand
- GetPosCommand
- wmx3Api::PMAxisControl

## Signatures

```cpp
WMX3APIFUNC GetPosCommand ( int axis , long * pPosition )
```

## Documentation

```cpp
WMX3APIFUNC GetPosCommand ( int axis , long * pPosition )
```

Source: classwmx3_api_1_1_p_m_axis_control.html#ad9bc4db3d12bdaed2a6c75777af45241

Get the current cycle position command of the axis.

Parameters [in] axis The axis to get the position command. [out] pPosition A pointer that will contain the position command.

Remarks

This function obtains the current cycle position command of an axis. This value is identical to the posCmd status obtained with the GetStatus function.
