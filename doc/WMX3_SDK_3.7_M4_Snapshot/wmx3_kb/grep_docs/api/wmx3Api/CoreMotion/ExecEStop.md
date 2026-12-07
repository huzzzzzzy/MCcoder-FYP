# wmx3Api::CoreMotion::ExecEStop

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::CoreMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::CoreMotion::ExecEStop
- ExecEStop
- wmx3Api::CoreMotion
- WMX3APIFUNC ExecEStop(EStopLevel::T level);
- CoreMotion

## Signatures

```cpp
WMX3APIFUNC ExecEStop ( EStopLevel::T level )
```

## Documentation

```cpp
WMX3APIFUNC ExecEStop ( EStopLevel::T level )
```

Source: classwmx3_api_1_1_core_motion.html#a2d6ea458ffd5473c6c0a275e6639bd45

Initiate an emergency stop to stop the motion of all axes.

Parameters [in] level The level of the emergency stop.

Remarks

This function is used to stop all axes in emergency situations.

The exact effect of the emergency stop will depend on the specified emergency stop "level". It is possible to call this function while the system is already in emergency stop state to increase the "level" of the emergency stop to a higher
level. However, this function cannot be used to reduce the "level" of the emergency stop to a lower level.

After an emergency stop is triggered, the system enters an emergency stop state and axes will be unable to be commanded. The ReleaseEStop API function must be called to release the emergency stop state and allow axes to be commanded again.
The current emergency stop state of the system can be read using the GetStatus function to obtain the emergencyStop and emergencyStopLevel statuses.

This function executes a software emergency stop, which is not suitable for critical emergencies. A hardware-based emergency stop must also be integrated physically on the machine.
