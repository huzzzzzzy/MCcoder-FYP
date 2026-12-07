# wmx3Api::Sync::SyncOptions

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Sync
Manual version: 3.6u1

Aliases:
- wmx3Api::Sync::SyncOptions
- SyncOptions
- Sync_SyncOptions
- Sync::SyncOptions
- useMasterFeedback

Source pages:
- classwmx3_api_1_1_sync_1_1_sync_options.html
- classwmx3_api_1_1_sync_1_1_sync_options.html

Qualified members:
- wmx3Api::Sync::SyncOptions::useMasterFeedback :: bool useMasterFeedback

## Overview

This class contains options for sync control.

## Data members

Data member: bool useMasterFeedback
Description: If TRUE, the command position of the slave axis is calculated from the feedback position of the master axis. If FALSE, the command position of the slave axis is calculated from the command position of the master axis. Normally,
this value is set to FALSE.
