# wmx3Api::CoreMotion::ReleaseEStop

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::CoreMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::CoreMotion::ReleaseEStop
- ReleaseEStop
- WMX3APIFUNC ReleaseEStop();
- wmx3Api::CoreMotion
- CoreMotion

## Signatures

```cpp
WMX3APIFUNC ReleaseEStop ( )
```

## Documentation

```cpp
WMX3APIFUNC ReleaseEStop ( )
```

Source: classwmx3_api_1_1_core_motion.html#ae3d2e1098aedb6a47f68c5be41608779

Clear the emergency stop state to allow the axes to be controlled again.

Remarks

This function clears the emergency stop state that is set by the ExecEStop function. See ExecEStop for additional information.
