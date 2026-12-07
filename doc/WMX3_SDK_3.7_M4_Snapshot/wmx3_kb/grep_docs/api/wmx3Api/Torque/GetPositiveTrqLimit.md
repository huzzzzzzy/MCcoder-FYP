# wmx3Api::Torque::GetPositiveTrqLimit

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Torque
Manual version: 3.6u1

Aliases:
- wmx3Api::Torque::GetPositiveTrqLimit
- GetPositiveTrqLimit
- WMX3APIFUNC GetPositiveTrqLimit(int axis, double *pTorque);
- wmx3Api::Torque
- Torque

## Signatures

```cpp
WMX3APIFUNC GetPositiveTrqLimit ( int axis , double * pTorque )
```

## Documentation

```cpp
WMX3APIFUNC GetPositiveTrqLimit ( int axis , double * pTorque )
```

Source: classwmx3_api_1_1_torque.html#ad9b0a7d4d640d976be8c688449236e4c

Get the maximum torque limit in the positive direction of an axis.

Parameters [in] axis The axis to get the torque limit. [out] pTorque A pointer to a double that will contain the positive torque limit, in units of %.

Remarks

This function gets the maximum torque output of an axis in the positive direction.

See the discussion under Positive Trq Limit for additional information regarding the parameter obtained by this function.
