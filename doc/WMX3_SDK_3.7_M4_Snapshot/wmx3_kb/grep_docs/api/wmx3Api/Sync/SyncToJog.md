# wmx3Api::Sync::SyncToJog

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Sync
Manual version: 3.6u1

Aliases:
- wmx3Api::Sync::SyncToJog
- SyncToJog
- wmx3Api::Sync
- WMX3APIFUNC SyncToJog(int slaveAxis, Profile *pProfile);
- Sync
- WMX3APIFUNC SyncToJog(int slaveAxis);

## Signatures

```cpp
WMX3APIFUNC SyncToJog ( int slaveAxis , Profile * pProfile )
```

```cpp
WMX3APIFUNC SyncToJog ( int slaveAxis )
```

## Overload 1

```cpp
WMX3APIFUNC SyncToJog ( int slaveAxis )
```

Source: classwmx3_api_1_1_sync.html#ace682700c05e166a7e2ab4ed7842c7ed

Resolve sync control for a slave axis, and immediately start a jog command for the slave axis with the velocity equal to the velocity that the slave axis was moving at.

Parameters [in] slaveAxis The slave axis to resolve sync.

Remarks

This function resolves sync control for a slave axis, and immediately starts a jog command for the slave axis. The velocity of the jog command will equal the velocity of the slave axis when this function is called.

Because the deceleration is not specified for the jog command, attempting to stop the jog command using the Stop function will cause the default deceleration (10000 user units per second) to be used. For most applications, the default
deceleration is not suitable, so the Stop function with a deceleration argument should be used instead.

## Overload 2

```cpp
WMX3APIFUNC SyncToJog ( int slaveAxis , Profile * pProfile )
```

Source: classwmx3_api_1_1_sync.html#a5c77c35c8c324c65c4f31912841c0061

Resolve sync control for a slave axis, and immediately start a jog command for the slave axis.

Parameters [in] slaveAxis The slave axis to resolve sync. [in] pProfile A pointer to a Profile class object that contains the profile parameters for the jog command.

Remarks

This function resolves sync control for a slave axis, and immediately starts a jog command for the slave axis. If the slave axis was in motion when this function is called, the initial velocity of the jog command will be the velocity of the
slave axis when this function is called (unless a non-zero startingVelocity is specified in the profile argument of this function, in which case that starting velocity will take precedence).
