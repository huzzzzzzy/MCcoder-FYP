# wmx3Api::Sync::SyncGroupStartupType

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Sync
Manual version: 3.6u1

Aliases:
- wmx3Api::Sync::SyncGroupStartupType
- SyncGroupStartupType
- Sync_SyncGroupStartupType
- Sync::SyncGroupStartupType
- Normal
- CatchUp

Source pages:
- classwmx3_api_1_1_sync_1_1_sync_group_startup_type.html
- classwmx3_api_1_1_sync_1_1_sync_group_startup_type.html

Enum values:
- wmx3Api::Sync::SyncGroupStartupType::Normal
- wmx3Api::Sync::SyncGroupStartupType::CatchUp

## Overview

This enumerator class enumerates startup types for a sync group.

## Enumerator documentation

Enumerator: wmx3Api::Sync::SyncGroupStartupType::Normal
Description: When the sync group is enabled, sync control will be started immediately. The master and slave axes will be synchronized based on their current command positions. For proper synchronization, gantry homing must be executed
again.

Enumerator: wmx3Api::Sync::SyncGroupStartupType::CatchUp
Description: The slave axis will catch up to the master axis position when reestablishing sync control. The catch up motion only occurs after homing has been completed for the sync group while sync control is established. When the sync
control is broken (for example, because one of the axis servos turned off) and subsequently restored, a catch up motion will occur to preserve the offset between the master and slave axes. For other sync startup types, reestablishing sync
control will reset the offset between the master and slave axes. This startup type will always generate a catchUpError error if the master or slave axis is a single turn axis, as the maxCatchUpDistance cannot be calculated.
