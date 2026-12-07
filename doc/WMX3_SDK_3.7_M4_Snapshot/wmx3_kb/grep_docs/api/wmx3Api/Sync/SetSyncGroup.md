# wmx3Api::Sync::SetSyncGroup

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Sync
Manual version: 3.6u1

Aliases:
- wmx3Api::Sync::SetSyncGroup
- SetSyncGroup
- WMX3APIFUNC SetSyncGroup(int groupId, SyncGroup syncGroup);
- wmx3Api::Sync
- Sync

## Signatures

```cpp
WMX3APIFUNC SetSyncGroup ( int groupId , SyncGroup syncGroup )
```

## Documentation

```cpp
WMX3APIFUNC SetSyncGroup ( int groupId , SyncGroup syncGroup )
```

Source: classwmx3_api_1_1_sync.html#ae104924d6cbc9a49aa5f4bc4c6464649

Set the axes and parameters of a synchronization group.

Parameters [in] groupId The sync group ID. This value must be between 0 and maxSyncGroup - 1. [in] syncGroup A pointer to a SyncGroup class object that specifies the sync group parameters.

Remarks

This function sets the settings of a sync group. The maximum number of sync groups that can be defined at once is equal to maxSyncGroup .

A sync group consists of one sync master axis and any number of slave axes. The sync group tracks the home done status of the sync group and any errors encountered during the sync operation. These statuses can be checked using the
GetSyncGroupStatus function.

A sync group must first be enabled using the EnableSyncGroup function before it has any effect. Once enabled, a sync group will automatically start sync control for the defined slave axes while they are in servo on ( Servo On is TRUE)
state.

If this function is called to redefine a sync group that is currently enabled, the sync group will return to disabled state and must be enabled again using the EnableSyncGroup function.

There are several sync group functions that cannot be replicated with normal sync control. For example, sync groups can be configured to turn all sync axis servos on or off together with the servoOnOffSynchronization option. Using the
CatchUp startup type, sync groups are able to execute catch up motion to restore the previous sync offset after sync is broken.

See also Sync Group
