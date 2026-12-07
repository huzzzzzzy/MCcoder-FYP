# wmx3Api::Velocity::SetMaxMotorSpeed

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Velocity
Manual version: 3.6u1

Aliases:
- wmx3Api::Velocity::SetMaxMotorSpeed
- SetMaxMotorSpeed
- WMX3APIFUNC SetMaxMotorSpeed(int axis, double speed);
- wmx3Api::Velocity
- Velocity

## Signatures

```cpp
WMX3APIFUNC SetMaxMotorSpeed ( int axis , double speed )
```

## Documentation

```cpp
WMX3APIFUNC SetMaxMotorSpeed ( int axis , double speed )
```

Source: classwmx3_api_1_1_velocity.html#aeae99235b7e4a2ae023c2212dba51ba9

Set the maximum motor speed of an axis.

Parameters [in] axis The axis to set the maximum motor speed of. [in] speed The maximum motor speed.

Remarks

This function sets the maximum motor speed of an axis. The speed of the axis in either direction during all motions will be limited to this value.

See the discussion under Max Motor Speed for additional information regarding the parameter set by this function.
