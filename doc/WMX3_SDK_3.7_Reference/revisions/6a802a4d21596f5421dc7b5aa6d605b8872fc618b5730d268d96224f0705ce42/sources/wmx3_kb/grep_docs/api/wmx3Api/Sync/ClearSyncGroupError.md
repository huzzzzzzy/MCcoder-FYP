# wmx3Api::Sync::ClearSyncGroupError

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::Sync

Aliases:
- wmx3Api::Sync::ClearSyncGroupError
- ClearSyncGroupError
- WMX3APIFUNC ClearSyncGroupError(int groupId);
- wmx3Api::Sync
- Sync

## Signatures

```cpp
WMX3APIFUNC ClearSyncGroupError ( int groupId )
```

## Documentation

```cpp
WMX3APIFUNC ClearSyncGroupError ( int groupId )
```

Source: classwmx3_api_1_1_sync.html#a1e144d8d231fca53fb41da2f5eb4e335

Clear all sync group errors of the specified sync group.

Parameters [in] groupId The sync group ID. This value must be between 0 and maxSyncGroup - 1.

Remarks

This function clears the catchUpError , syncError , axisError , and interruptError errors of the specified sync group to 0.
