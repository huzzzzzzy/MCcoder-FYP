# wmx3Api::Velocity::GetMaxMotorSpeed

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Velocity
Manual version: 3.6u1

Aliases:
- wmx3Api::Velocity::GetMaxMotorSpeed
- GetMaxMotorSpeed
- WMX3APIFUNC GetMaxMotorSpeed(int axis, double *pSpeed);
- wmx3Api::Velocity
- Velocity

## Signatures

```cpp
WMX3APIFUNC GetMaxMotorSpeed ( int axis , double * pSpeed )
```

## Documentation

```cpp
WMX3APIFUNC GetMaxMotorSpeed ( int axis , double * pSpeed )
```

Source: classwmx3_api_1_1_velocity.html#a3b40275be44e02ea49f0cd59c98efbcb

Get the maximum motor speed of an axis.

Parameters [in] axis The axis to get the maximum motor speed of. [out] pSpeed A pointer to a double that will contain the maximum motor speed.

Remarks

This function gets the maximum motor speed of an axis.

See the discussion under Max Motor Speed for additional information regarding the parameter set by this function.
