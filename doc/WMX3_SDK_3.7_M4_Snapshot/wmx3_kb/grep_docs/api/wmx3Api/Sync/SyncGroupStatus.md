# wmx3Api::Sync::SyncGroupStatus

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Sync
Manual version: 3.6u1

Aliases:
- wmx3Api::Sync::SyncGroupStatus
- SyncGroupStatus
- Sync_SyncGroupStatus
- Sync::SyncGroupStatus
- enabled
- homeDone
- catchUpError
- syncError
- axisError
- interruptError

Source pages:
- classwmx3_api_1_1_sync_1_1_sync_group_status.html
- classwmx3_api_1_1_sync_1_1_sync_group_status.html

Qualified members:
- wmx3Api::Sync::SyncGroupStatus::enabled :: unsigned char enabled
- wmx3Api::Sync::SyncGroupStatus::homeDone :: unsigned char homeDone
- wmx3Api::Sync::SyncGroupStatus::catchUpError :: unsigned char catchUpError
- wmx3Api::Sync::SyncGroupStatus::syncError :: unsigned char syncError
- wmx3Api::Sync::SyncGroupStatus::axisError :: unsigned char axisError
- wmx3Api::Sync::SyncGroupStatus::interruptError :: unsigned char interruptError

## Overview

This class contains the current status of a sync group channel.

## Data members

Data member: unsigned char enabled
Description: 0: Sync group control is disabled, 1: Sync group control is enabled.

Data member: unsigned char homeDone
Description: 0: Sync group has not finished homing, 1: Sync group has finished homing.

Data member: unsigned char catchUpError
Description: 0: Sync group has not encountered a catch up error, 1: Sync group has encountered a catch up error. A catch up error occurs during catch up motion when the difference between the command positions of the master and slave axes
exceeds maxCatchUpDistance while the startupType is CatchUp and homing is complete.

Data member: unsigned char syncError
Description: 0: Sync group has not encountered a sync error, 1: Sync group has encountered a sync error. A sync error occurs when the difference between the feedback positions of the master and slave axes exceeds syncErrorTolerance after
homing is complete.

Data member: unsigned char axisError
Description: 0: No sync group axis error is detected. 1: Sync group was enabled while one or more axes in the sync group is also in another enabled sync group.

Data member: unsigned char interruptError
Description: 0: No sync group interrupt error is detected. 1: Sync group was enabled while containing axes from different interrupts (cyclic handlers).
