# wmx3Api::Sync::GetSyncGroup

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::Sync

Aliases:
- wmx3Api::Sync::GetSyncGroup
- GetSyncGroup
- WMX3APIFUNC GetSyncGroup(int groupId, SyncGroup *pSyncGroup);
- wmx3Api::Sync
- Sync

## Signatures

```cpp
WMX3APIFUNC GetSyncGroup ( int groupId , SyncGroup * pSyncGroup )
```

## Documentation

```cpp
WMX3APIFUNC GetSyncGroup ( int groupId , SyncGroup * pSyncGroup )
```

Source: classwmx3_api_1_1_sync.html#aa2a7165e137595403e52c09d235cf386

Get the axes and parameters of a sync group.

Parameters [in] groupId The sync group ID. This value must be between 0 and maxSyncGroup - 1. [out] pSyncGroup A pointer to a SyncGroup class object that specifies the sync group parameters.

Remarks

This function gets the settings of a particular sync group. To get for the statuses of the sync group, including whether the sync group is enabled, use the GetSyncGroupStatus function.
