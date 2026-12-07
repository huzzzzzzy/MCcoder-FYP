# wmx3Api::AxisSyncMode

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::AxisSyncMode
- AxisSyncMode
- NoSync
- NoOffset
- VelocityOffset
- SymmetricVelocityOffset

Source pages:
- classwmx3_api_1_1_axis_sync_mode.html
- classwmx3_api_1_1_axis_sync_mode.html

Enum values:
- wmx3Api::AxisSyncMode::NoSync
- wmx3Api::AxisSyncMode::NoOffset
- wmx3Api::AxisSyncMode::VelocityOffset
- wmx3Api::AxisSyncMode::SymmetricVelocityOffset

## Overview

This enumerator class enumerates the sync control modes of an axis.

## Enumerator documentation

Enumerator: wmx3Api::AxisSyncMode::NoSync
Description: The axis is not a sync slave

Enumerator: wmx3Api::AxisSyncMode::NoOffset
Description: The axis is a sync slave, and no offset compensation is enabled

Enumerator: wmx3Api::AxisSyncMode::VelocityOffset
Description: The axis is a sync slave, and velocity offset compensation is enabled

Enumerator: wmx3Api::AxisSyncMode::SymmetricVelocityOffset
Description: The axis is a sync slave, and symmetric velocity offset compensation is enabled
