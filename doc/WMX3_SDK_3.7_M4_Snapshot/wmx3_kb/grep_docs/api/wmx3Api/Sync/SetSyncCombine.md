# wmx3Api::Sync::SetSyncCombine

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Sync
Manual version: 3.6u1

Aliases:
- wmx3Api::Sync::SetSyncCombine
- SetSyncCombine
- WMX3APIFUNC SetSyncCombine(int masterAxis1, int masterAxis2, int slaveAxis, SyncCombineOptions *pSyncCombineOptions = NULL);
- wmx3Api::Sync
- Sync

## Signatures

```cpp
WMX3APIFUNC SetSyncCombine ( int masterAxis1 , int masterAxis2 , int slaveAxis , SyncCombineOptions * pSyncCombineOptions = NULL )
```

## Documentation

```cpp
WMX3APIFUNC SetSyncCombine ( int masterAxis1 , int masterAxis2 , int slaveAxis , SyncCombineOptions * pSyncCombineOptions = NULL )
```

Source: classwmx3_api_1_1_sync.html#aea852ab03c47a1744727eda2c417b85b

Combine the position commands of two master axes and set it as the position command of a slave axis.

Parameters [in] masterAxis1 The first master axis. [in] masterAxis2 The second master axis. [in] slaveAxis The slave axis. [in] pSyncCombineOptions An optional argument that is used to specify additional options for the sync control.

Remarks

Combine sync is a special type of sync control in which two master axes control a slave axis. The cyclic position command of the slave axis will be set equal to the sum of the cyclic position commands of the two master axes.

Upon initiating combine sync control, a single offset to the slave axis will be calculated so that the current position command of the slave axis equals the sum of the position commands of the two master axes.

When this function returns, sync control is already established. The master axes can be moved immediately.

Both master axes and the slave axis must not be in motion (must be in Idle operation state) when this function is called.

The slave axis servo must be in Servo On state when this function is executed. The master axis servos may be on or off.

The slave axis must not be a sync master of any other axis.

The Master Desync Type and Slave Desync Type parameters can be set to automatically stop or turn off the axis servo when synchronization is broken.

Single turn mode is not supported in combine sync control. An error will be returned when attempting to start combine sync control for axes in single turn mode.

The VelocityOffset and SymmetricVelocityOffset sync offset compensation modes are not supported when operating combine sync control.

Homing is not supported in combine sync control. Attempting to start homing for combine sync axes will cause the homing function to return an error.

The ResolveSync function can be used resolve combine sync control and regular sync control.

Slave axes which are controlled with combine sync will have an operation state of Sync in the Op State status returned by the GetStatus function. The axis numbers of the two master axes can be found in the Master Axis and Second Master Axis
statuses returned by the GetStatus function.

When the slave servo turns off ( Servo On becomes FALSE), synchronous control is resolved for that slave axis. This function must be called again to reestablish synchronous control for that axis.

See also Combine Sync
