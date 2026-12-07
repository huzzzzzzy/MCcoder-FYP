# wmx3Api::Sync::SyncGroup

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Sync
Manual version: 3.6u1

Aliases:
- wmx3Api::Sync::SyncGroup
- SyncGroup
- Sync_SyncGroup
- Sync::SyncGroup
- masterAxis
- slaveAxisCount
- slaveAxis
- servoOnOffSynchronization
- startupType
- gantryLoopCycleRatio
- maxCatchUpDistance
- catchUpVelocity
- catchUpAcc
- syncErrorTolerance
- useMasterFeedback

Source pages:
- classwmx3_api_1_1_sync_1_1_sync_group.html
- classwmx3_api_1_1_sync_1_1_sync_group.html

Qualified members:
- wmx3Api::Sync::SyncGroup::masterAxis :: int masterAxis
- wmx3Api::Sync::SyncGroup::slaveAxisCount :: int slaveAxisCount
- wmx3Api::Sync::SyncGroup::servoOnOffSynchronization :: unsigned char servoOnOffSynchronization
- wmx3Api::Sync::SyncGroup::startupType :: SyncGroupStartupType::T startupType
- wmx3Api::Sync::SyncGroup::gantryLoopCycleRatio :: unsigned int gantryLoopCycleRatio
- wmx3Api::Sync::SyncGroup::maxCatchUpDistance :: double maxCatchUpDistance
- wmx3Api::Sync::SyncGroup::catchUpVelocity :: double catchUpVelocity
- wmx3Api::Sync::SyncGroup::catchUpAcc :: double catchUpAcc
- wmx3Api::Sync::SyncGroup::syncErrorTolerance :: double syncErrorTolerance
- wmx3Api::Sync::SyncGroup::useMasterFeedback :: unsigned char useMasterFeedback

## Overview

This class contains settings for a sync group.

## Data members

Data member: int masterAxis
Description: The master axis.

Data member: int slaveAxisCount
Description: The number of slave axes in this sync group.

Data member: int slaveAxis [ constants::maxAxes -1]
Description: The slave axis.

Data member: unsigned char servoOnOffSynchronization
Description: When this parameter is set to 1, if any of the sync axes (master or slave) enters servo off state for any reason (such as user input or amp alarm), the remaining axes in the sync group are sent a servo off signal. Similarly, if
any of the sync axes receives a servo on signal, the remaining axes in the sync group are sent a servo on signal. When this parameter is set to 0, the servo on/off signals of the sync axes are handled individually by each axis.

Data member: SyncGroupStartupType::T startupType
Description: The startup type of the sync group.

Data member: unsigned int gantryLoopCycleRatio
Description: The ratio of cycles to update the velocity offset (used for sync compensation calculations) and the total cycles. If set to 0 or 1, the velocity offset is updated every communication cycle. If set to a value larger than 1, the
velocity offset if only updated once that many communication cycles.

Data member: double maxCatchUpDistance
Description: The maximum distance at which a catch up motion is executed when reestablishing sync control. If the difference between the master and slave axis command positions exceeds this distance, a sync error will be generated (the sync
error can be checked in syncError returned by GetSyncGroupStatus ). This parameter only applies if startupType is set to CatchUp .

Data member: double catchUpVelocity
Description: The velocity to use during the sync catch up motion when reestablishing sync control. This parameter is only applicable when the startupType is CatchUp .

Data member: double catchUpAcc
Description: The acceleration to use during the sync catch up motion when reestablishing sync control. This parameter is only applicable when the startupType is CatchUp .

Data member: double syncErrorTolerance
Description: The maximum difference between the master and slave axis feedback positions that can be tolerated. If the difference between the master axis feedback position and the slave axis feedback position (for 0 sync offset case)
exceeds this value, a sync error will be generated. This parameter is disabled and no sync error is generated when set to 0. This error will be detected only if the sync group has completed homing (the sync group homeDone status is 1) and
the master axis is in servo on state.

Data member: unsigned char useMasterFeedback
Description: If set to 1, the command position of the slave axis is calculated from the feedback position of the master axis. If set to 0, the command position of the slave axis is calculated from the command position of the master axis.
Normally, this value is set to 0.
