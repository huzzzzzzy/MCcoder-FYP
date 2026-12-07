# wmx3Api::Torque::GetNegativeTrqLimit

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Torque
Manual version: 3.6u1

Aliases:
- wmx3Api::Torque::GetNegativeTrqLimit
- GetNegativeTrqLimit
- WMX3APIFUNC GetNegativeTrqLimit(int axis, double *pTorque);
- wmx3Api::Torque
- Torque

## Signatures

```cpp
WMX3APIFUNC GetNegativeTrqLimit ( int axis , double * pTorque )
```

## Documentation

```cpp
WMX3APIFUNC GetNegativeTrqLimit ( int axis , double * pTorque )
```

Source: classwmx3_api_1_1_torque.html#a3176b386a4f8ae3c6666ea3cf8847181

Get the maximum torque limit in the negative direction of an axis.

Parameters [in] axis The axis to get the torque limit. [out] pTorque A pointer to a double that will contain the negative torque limit, in units of %.

Remarks

This function gets the maximum torque output of an axis in the negative direction.

See the discussion under Negative Trq Limit for additional information regarding the parameter obtained by this function.
