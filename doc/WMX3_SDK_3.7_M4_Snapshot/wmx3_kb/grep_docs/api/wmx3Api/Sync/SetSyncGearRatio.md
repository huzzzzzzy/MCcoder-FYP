# wmx3Api::Sync::SetSyncGearRatio

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Sync
Manual version: 3.6u1

Aliases:
- wmx3Api::Sync::SetSyncGearRatio
- SetSyncGearRatio
- wmx3Api::Sync
- WMX3APIFUNC SetSyncGearRatio(int slaveAxis, double gearRatio, Profile *pProfile);
- Sync
- WMX3APIFUNC SetSyncGearRatio(int masterAxis, int slaveAxis, double gearRatio, Profile *pProfile);

## Signatures

```cpp
WMX3APIFUNC SetSyncGearRatio ( int slaveAxis , double gearRatio , Profile * pProfile )
```

```cpp
WMX3APIFUNC SetSyncGearRatio ( int masterAxis , int slaveAxis , double gearRatio , Profile * pProfile )
```

## Overload 1

```cpp
WMX3APIFUNC SetSyncGearRatio ( int masterAxis , int slaveAxis , double gearRatio , Profile * pProfile )
```

Source: classwmx3_api_1_1_sync.html#a66b4bcff8769008d9cf3dfa2a26f18d7

Establish sync control between two axes, and set the sync gear ratio between a sync slave axis and the master axis.

Parameters [in] masterAxis The master axis. [in] slaveAxis The slave axis to apply the sync gear ratio. [in] gearRatio The sync gear ratio to apply. [in] pProfile A pointer to a Profile class object that contains the profile to use when
applying the sync gear ratio.

Remarks

This function is similar to SetSyncGearRatio , but this function will also establish sync control between the specified master and slave axes if they are not synchornized already.

When this function establishes sync control, the command position of the slave axis at the time that this function is called becomes synchronized to the command position of the master axis at the time that this function is called.

When this function establishes sync control, the master axis can be moved immediately after this function returns.

Unlike many other sync functions, this function is also able to establish sync control while the master and slave axes are not in Idle state. The slave axis will catch up to the master axis velocity using the profile parameters passed to
this function. Sync control is established at the position that the slave axis velocity catches up the master axis velocity.

If the specified slave axis has already established sync control with the specified master axis, this function behaves the same as SetSyncGearRatio . If the specified slave axis is synchronized to a different master axis, an error will be
returned.

See also Sync Gear Ratio

## Overload 2

```cpp
WMX3APIFUNC SetSyncGearRatio ( int slaveAxis , double gearRatio , Profile * pProfile )
```

Source: classwmx3_api_1_1_sync.html#ac21fc786601ca46f9a55705c53974857

Set the sync gear ratio between a sync slave axis and the master axis.

Parameters [in] slaveAxis The slave axis to apply the sync gear ratio. [in] gearRatio The sync gear ratio to apply. [in] pProfile A pointer to a Profile class object that contains the profile to use when applying the sync gear ratio.

Remarks

The sync gear ratio is the ratio between the slave axis position command and the master axis position command. The amount that the master axis moves during one cycle is multiplied by the sync gear ratio to calculate the amount that the
slave axis moves during that cycle.

The sync gear ratio can be any value between 0.000001 and 2147483647, or any value between -0.000001 and -2147483647. A negative sync gear ratio will cause the slave axis to move in the opposite direction as the master axis.

A sync gear ratio with magnitude greater than 1 causes the slave axis to move at a greater velocity (in terms of user units of the slave axis) than the master axis. A sync gear ratio with magnitude less than 1 causes the slave axis to move
at a smaller velocity (in terms of user units of the slave axis) than the master axis.

The sync gear ratio may be changed while the master and slave axes are in motion.

If the sync gear ratio is changed while the master and slave axes are in motion, the new sync gear ratio is not applied immediately to prevent the slave axis velocity from suddenly changing. The slave axis will shift from the current
velocity to the velocity that would be commanded by the new gear ratio using the specified profile parameters (profile type, velocity, acceleration, etc.). The slave axis will follow any changes to the master axis velocity during the catch
up motion, but the total time taken for the catch up motion to complete will not be affected by changes in the master axis velocity.

The sync gear ratio may not be changed while the axis has still only partially applied a previous sync phase shift or a sync gear shift. Whether a sync axis is currently in the middle of applying a sync phase shift or sync gear shift can be
checked with the Detail Op State status. An axis executing phase shift will be in the Sync_PhaseShift state and an axis executing gear shift will be in the Sync_GearShift state.

This function causes the sync offset between the slave and master positions to change based on the gear ratio and the position and velocity of the master axis at the time that this function is called. A phase shift operation such as
SetAbsoluteSyncPhase may be necessary after this operation completes.

Example:

The master and slave axes are moving at a rate of 10000 pulses per second when this function is called with a sync gear ratio of 2. The new slave axis velocity is 20000 pulses per second, but the slave axis does not instantly change to this
velocity. Instead, the slave axis gradually ramps to to this velocity using the profile parameters passed to this function. If the master axis velocity changes to 30000 pulses per second while the slave axis is shifting to the new gear
ratio, the slave axis will ramp up to 60000 pulses per second, but the total time taken to shift the gear ratio remains the same.

If the master and slave axes are not in motion when this function is executed, the slave will instantly shift to the new gear ratio.

The currently applied sync gear ratio can be obtained by checking the Sync Gear Ratio status.

The sync gear ratio operates independently from the Gear Ratio Numerator and Gear Ratio Denominator parameters.

See also Sync Gear Ratio
