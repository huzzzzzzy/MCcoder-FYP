# wmx3Api::Sync::SyncCombineOptions

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Sync
Manual version: 3.6u1

Aliases:
- wmx3Api::Sync::SyncCombineOptions
- SyncCombineOptions
- Sync_SyncCombineOptions
- Sync::SyncCombineOptions
- useMaster1Feedback
- useMaster2Feedback

Source pages:
- classwmx3_api_1_1_sync_1_1_sync_combine_options.html
- classwmx3_api_1_1_sync_1_1_sync_combine_options.html

Qualified members:
- wmx3Api::Sync::SyncCombineOptions::useMaster1Feedback :: bool useMaster1Feedback
- wmx3Api::Sync::SyncCombineOptions::useMaster2Feedback :: bool useMaster2Feedback

## Overview

This class contains options for combine sync control.

## Data members

Data member: bool useMaster1Feedback
Description: If TRUE, the command position of the slave axis is calculated from the feedback position of the first master axis. If FALSE, the command position of the slave axis is calculated from the command position of the first master
axis. Normally, this value is set to FALSE.

Data member: bool useMaster2Feedback
Description: If TRUE, the command position of the slave axis is calculated from the feedback position of the second master axis. If FALSE, the command position of the slave axis is calculated from the command position of the second master
axis. Normally, this value is set to FALSE.
