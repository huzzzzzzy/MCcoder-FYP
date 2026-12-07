# wmx3Api::Sync::GetSyncGroupStatus

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Sync
Manual version: 3.6u1

Aliases:
- wmx3Api::Sync::GetSyncGroupStatus
- GetSyncGroupStatus
- WMX3APIFUNC GetSyncGroupStatus(int groupId, SyncGroupStatus *pStatus);
- wmx3Api::Sync
- Sync

## Signatures

```cpp
WMX3APIFUNC GetSyncGroupStatus ( int groupId , SyncGroupStatus * pStatus )
```

## Documentation

```cpp
WMX3APIFUNC GetSyncGroupStatus ( int groupId , SyncGroupStatus * pStatus )
```

Source: classwmx3_api_1_1_sync.html#a266bf00a5c1703399290ece88dc5530e

Read the current status of the specified sync group.

Parameters [in] groupId The sync group ID. This value must be between 0 and maxSyncGroup - 1. [out] pStatus A pointer to an object of the class SyncGroupStatus that contains the sync group status.

Remarks

This function gets the current status of a sync group.
