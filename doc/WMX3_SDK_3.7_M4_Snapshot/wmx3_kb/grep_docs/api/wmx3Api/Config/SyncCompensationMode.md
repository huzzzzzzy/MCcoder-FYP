# wmx3Api::Config::SyncCompensationMode

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::SyncCompensationMode
- SyncCompensationMode
- Config_SyncCompensationMode
- Config::SyncCompensationMode
- C++ : None -> Python : PyNone
- None
- VelocityOffset
- SymmetricVelocityOffset

Source pages:
- classwmx3_api_1_1_config_1_1_sync_compensation_mode.html
- classwmx3_api_1_1_config_1_1_sync_compensation_mode.html

Enum values:
- wmx3Api::Config::SyncCompensationMode::None
- wmx3Api::Config::SyncCompensationMode::VelocityOffset
- wmx3Api::Config::SyncCompensationMode::SymmetricVelocityOffset

## Overview

This enumerator class enumerates the sync compensation modes. The sync compensation mode determines any compensation to apply to improve the sync control between the master and slave axes.

## Enumerator documentation

Enumerator: wmx3Api::Config::SyncCompensationMode::None
Description: No additional sync compensation will be applied.

Enumerator: wmx3Api::Config::SyncCompensationMode::VelocityOffset
Description: The difference between the master axis feedback position and the slave axis feedback position will be multiplied by the Sync Gain and added to the velocity loop of the slave axis. The velocityOffsetSupport value obtained by the
GetStatus function must be TRUE for the slave axis for this sync compensation mode to have an effect. If velocityOffsetSupport is FALSE, the servo is not configured to receive a velocity offset input or the servo does not support the
velocity offset input.

Enumerator: wmx3Api::Config::SyncCompensationMode::SymmetricVelocityOffset
Description: The difference between the master axis feedback position and the slave axis feedback position will be multiplied by the Sync Gain and added to the velocity loop of the slave axis and subtracted from the velocity loop of the
master axis. The velocityOffsetSupport value obtained by the GetStatus function must be TRUE for the slave and master axes for this sync compensation mode to have an effect. If velocityOffsetSupport is FALSE, the servo is not configured to
receive a velocity offset input or the servo does not support the velocity offset input.
