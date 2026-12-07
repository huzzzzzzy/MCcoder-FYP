# wmx3Api::Torque::GetMaxTrqLimit

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Torque
Manual version: 3.6u1

Aliases:
- wmx3Api::Torque::GetMaxTrqLimit
- GetMaxTrqLimit
- WMX3APIFUNC GetMaxTrqLimit(int axis, double *pTorque);
- wmx3Api::Torque
- Torque

## Signatures

```cpp
WMX3APIFUNC GetMaxTrqLimit ( int axis , double * pTorque )
```

## Documentation

```cpp
WMX3APIFUNC GetMaxTrqLimit ( int axis , double * pTorque )
```

Source: classwmx3_api_1_1_torque.html#ab5e0026179ac3de517f4ba213a1524d3

Get the maximum torque limit of an axis.

Parameters [in] axis The axis to get the torque limit. [out] pTorque A pointer to a double that will contain the maximum torque limit, in units of %.

Remarks

This function gets the maximum torque output of an axis.

See the discussion under Max Trq Limit for additional information regarding the parameter obtained by this function.
