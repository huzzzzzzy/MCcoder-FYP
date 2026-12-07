# wmx3Api::PMAxisControl::SetTrqProfile

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::PMAxisControl

Aliases:
- wmx3Api::PMAxisControl::SetTrqProfile
- SetTrqProfile
- wmx3Api::PMAxisControl

## Signatures

```cpp
WMX3APIFUNC SetTrqProfile ( TorqueProfile * pTrqProfile )
```

## Documentation

```cpp
WMX3APIFUNC SetTrqProfile ( TorqueProfile * pTrqProfile )
```

Source: classwmx3_api_1_1_p_m_axis_control.html#abec7252137a85df0f448de512c5b94f4

Set the torque profile.

Parameters [in] pTrqProfile A pointer to the torque profile.

Remarks

The torque profile set by this function is used for torque commands executed by the axis.
