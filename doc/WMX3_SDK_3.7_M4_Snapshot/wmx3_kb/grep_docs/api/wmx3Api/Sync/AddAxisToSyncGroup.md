# wmx3Api::Sync::AddAxisToSyncGroup

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Sync
Manual version: 3.6u1

Aliases:
- wmx3Api::Sync::AddAxisToSyncGroup
- AddAxisToSyncGroup
- WMX3APIFUNC AddAxisToSyncGroup(int groupId, int axis, unsigned char isMaster);
- wmx3Api::Sync
- Sync

## Signatures

```cpp
WMX3APIFUNC AddAxisToSyncGroup ( int groupId , int axis , unsigned char isMaster )
```

## Documentation

```cpp
WMX3APIFUNC AddAxisToSyncGroup ( int groupId , int axis , unsigned char isMaster )
```

Source: classwmx3_api_1_1_sync.html#aafd7a666048e2dd4116807a40bc653a1

Add another axis to an existing sync group.

Parameters [in] groupId The sync group ID. This value must be between 0 and maxSyncGroup - 1. [in] axis The axis to add to the sync group. [in] isMaster 0: The axis is a slave axis; 1: The axis is a master axis.

Remarks

This function adds an axis to a sync group. A slave axis or a master axis can be added, depending on the value of the isMaster argument.

Adding a master axis will remove any existing master axis from the sync group. A sync group may only have one master axis at any time.

If a master axis is added, but the axis is already one of the slave axes in the sync group, the axis will become the master axis and no longer be a slave axis.

If a slave axis is added, but the axis is already the master axis of the sync group, the axis will become a slave axis and the sync group will have no master axis (until a new master axis is added).

Calling this function on a sync group that is currently enabled will disable it. The sync group must be enabled again using the EnableSyncGroup function.
