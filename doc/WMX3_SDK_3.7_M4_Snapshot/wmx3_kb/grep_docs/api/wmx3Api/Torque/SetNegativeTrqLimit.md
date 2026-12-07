# wmx3Api::Torque::SetNegativeTrqLimit

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Torque
Manual version: 3.6u1

Aliases:
- wmx3Api::Torque::SetNegativeTrqLimit
- SetNegativeTrqLimit
- WMX3APIFUNC SetNegativeTrqLimit(int axis, double torque);
- wmx3Api::Torque
- Torque

## Signatures

```cpp
WMX3APIFUNC SetNegativeTrqLimit ( int axis , double torque )
```

## Documentation

```cpp
WMX3APIFUNC SetNegativeTrqLimit ( int axis , double torque )
```

Source: classwmx3_api_1_1_torque.html#a2d85b5721e33dbbf14655755898fc9d9

Set the maximum torque limit in the negative direction of an axis.

Parameters [in] axis The axis to set the torque limit. [in] torque The maximum torque that the axis will apply in the negative direction, in units of %.

Remarks

This function sets the maximum torque output of an axis in the negative direction. The axis servo will only apply up to the maximum torque limit set using this function in the negative direction.

See the discussion under Negative Trq Limit for additional information regarding the parameter set by this function.
