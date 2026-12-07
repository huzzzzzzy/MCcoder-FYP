# wmx3Api::Sync::SetSyncMasterSlave

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Sync
Manual version: 3.6u1

Aliases:
- wmx3Api::Sync::SetSyncMasterSlave
- SetSyncMasterSlave
- WMX3APIFUNC SetSyncMasterSlave(int masterAxis, int slaveAxis, SyncOptions *pSyncOptions = NULL);
- wmx3Api::Sync
- Sync

## Signatures

```cpp
WMX3APIFUNC SetSyncMasterSlave ( int masterAxis , int slaveAxis , SyncOptions * pSyncOptions = NULL )
```

## Documentation

```cpp
WMX3APIFUNC SetSyncMasterSlave ( int masterAxis , int slaveAxis , SyncOptions * pSyncOptions = NULL )
```

Source: classwmx3_api_1_1_sync.html#a59dd338c78663f1714effe54c3313906

Establish synchronous control between a master axis and a slave axis.

Parameters [in] masterAxis The master axis. [in] slaveAxis The slave axis. [in] pSyncOptions An optional argument that is used to specify additional options for the sync control.

Remarks

This function starts sync control between a master axis and a slave axis. The command position of the slave axis at the time that this function is executed becomes synchronized to the command position of the master axis at the time that
this function is executed. Any subsequent changes to the master axis command position will also be added to the slave axis command position.

A slave axis will follow the movements of the master axis.

When this function returns, sync control is already established. The master axis can be moved immediately.

The master and slave axes must not be in motion (must be in Idle operation state) when this function is called. To start synchronization with a master axis that is in motion, use the SetSyncGearRatio function (with a gear ratio of 1)
instead.

The slave axis servo must be in Servo On state when this function is executed. The master axis servo may be on or off.

The slave axis must not be a sync master of any other axis.

The Master Desync Type and Slave Desync Type parameters can be set to automatically stop or turn off the axis servo when synchronization is broken.

The Single Turn Mode parameter must be set to the same value for the master and slave axes (this parameter must be enabled or disabled for both axes). If the Single Turn Mode parameter is set to enabled, then the master and slave axes must
have the same Single Turn Encoder Count .

When the slave servo turns off ( Servo On becomes FALSE), synchronous control is resolved for that slave axis. This function must be called again to reestablish synchronous control for that axis.

See also Synchronization
