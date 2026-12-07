# wmx3Api::Sync::RemoveAxisFromSyncGroup

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Sync
Manual version: 3.6u1

Aliases:
- wmx3Api::Sync::RemoveAxisFromSyncGroup
- RemoveAxisFromSyncGroup
- WMX3APIFUNC RemoveAxisFromSyncGroup(int groupId, int axis);
- wmx3Api::Sync
- Sync

## Signatures

```cpp
WMX3APIFUNC RemoveAxisFromSyncGroup ( int groupId , int axis )
```

## Documentation

```cpp
WMX3APIFUNC RemoveAxisFromSyncGroup ( int groupId , int axis )
```

Source: classwmx3_api_1_1_sync.html#ac074374c3ed36f5e38f7f8212db6cabc

Remove an axis from an existing sync group.

Parameters [in] groupId The sync group ID. This value must be between 0 and maxSyncGroup - 1. [in] axis The axis to remove from the sync group.

Remarks

This function removes an axis from the sync group.

Calling this function on a sync group that is currently enabled will disable it. The sync group must be enabled again using the EnableSyncGroup function.
