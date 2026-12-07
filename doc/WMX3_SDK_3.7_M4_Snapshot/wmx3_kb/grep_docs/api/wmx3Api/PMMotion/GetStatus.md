# wmx3Api::PMMotion::GetStatus

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::PMMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::PMMotion::GetStatus
- GetStatus
- wmx3Api::PMMotion

## Signatures

```cpp
WMX3APIFUNC GetStatus ( PMMotionStatus * status )
```

## Documentation

```cpp
WMX3APIFUNC GetStatus ( PMMotionStatus * status )
```

Source: classwmx3_api_1_1_p_m_motion.html#a3f96f4b214b0d9c9b625ef6e516a3ec4

Read the system status of PM motion from the engine.

Parameters [out] status A pointer to an object of the PMMotionStatus class that will be filled in with the current PM motion system status.

Remarks

This function obtains the system status of PM motion. This function is typically called at regular intervals using a timer loop in order to monitor the status of the system and update the user interface.

Statuses will be taken from a snapshot from the last communication cycle. This ensures that the statuses are not taken from two different communication cycles, e.g. the position data of axis 0 is from one cycle and the position data of axis
1 is from the next cycle.

This function has a comparatively low execution overhead, as the statuses are read directly from memory without communicating with the engine.
