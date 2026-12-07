# wmx3Api::Sync::SetAbsoluteSyncPhase

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Sync
Manual version: 3.6u1

Aliases:
- wmx3Api::Sync::SetAbsoluteSyncPhase
- SetAbsoluteSyncPhase
- WMX3APIFUNC SetAbsoluteSyncPhase(int slaveAxis, double phase, Profile *pProfile);
- wmx3Api::Sync
- Sync

## Signatures

```cpp
WMX3APIFUNC SetAbsoluteSyncPhase ( int slaveAxis , double phase , Profile * pProfile )
```

## Documentation

```cpp
WMX3APIFUNC SetAbsoluteSyncPhase ( int slaveAxis , double phase , Profile * pProfile )
```

Source: classwmx3_api_1_1_sync.html#a807951c1ce9b8f2c7296fe042e6439d7

Set the absolute sync phase of a slave axis.

Parameters [in] slaveAxis The slave axis to apply the sync phase. [in] phase The absolute sync phase to apply. [in] pProfile A pointer to a Profile class object that contains the profile to use when applying the phase.

Remarks

This function sets the absolute sync phase of a slave axis. The sync phase is an additional offset that is applied to the sync slave axis but not the master axis.

The sync phase is 0 when sync control is started.

The slave will shift from the master axis by the sync phase amount using the specified profile. The time taken for the slave to completely shift by the sync phase amount will depend on the specified profile type, velocity, acceleration,
etc.

The sync phase may be changed while the master and slave axes are in motion.

The sync phase may not be changed while the axis has still only partially applied a previous sync phase shift or a sync gear shift. Whether a sync axis is currently in the middle of applying a sync phase shift or sync gear shift can be
checked with the Detail Op State status. An axis executing phase shift will be in the Sync_PhaseShift state and an axis executing gear shift will be in the Sync_GearShift state.

The currently applied sync phase can be obtained by checking the Sync Phase Offset status. An absolute phase that is greater than the currently applied sync phase will cause the slave to shift in the positive direction. An absolute phase
that is less than the currently applied sync phase will cause the slave to shift in the negative direction.

See also Sync Phase Offset
