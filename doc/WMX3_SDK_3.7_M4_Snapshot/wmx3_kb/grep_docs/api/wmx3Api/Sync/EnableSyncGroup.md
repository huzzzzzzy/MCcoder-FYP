# wmx3Api::Sync::EnableSyncGroup

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Sync
Manual version: 3.6u1

Aliases:
- wmx3Api::Sync::EnableSyncGroup
- EnableSyncGroup
- WMX3APIFUNC EnableSyncGroup(int groupId, unsigned char enable);
- wmx3Api::Sync
- Sync

## Signatures

```cpp
WMX3APIFUNC EnableSyncGroup ( int groupId , unsigned char enable )
```

## Documentation

```cpp
WMX3APIFUNC EnableSyncGroup ( int groupId , unsigned char enable )
```

Source: classwmx3_api_1_1_sync.html#a4029f09a3acb030fb09ad16f94c5423b

Enable or disable a sync group.

Parameters [in] groupId The sync group ID. This value must be between 0 and maxSyncGroup - 1. [in] enable 0: Disable the sync group; 1: Enable the sync group.

Remarks

This functions enables or disables a sync group. A sync group must be enabled before it has any effect.
