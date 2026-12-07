# wmx3Api::DetailOperationState

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::DetailOperationState
- DetailOperationState
- Idle
- Pos
- Pos_OverrideSetup
- Pos_WaitingForTrigger
- Jog
- Jog_OverrideSetup
- Home
- Sync
- Sync_PhaseShift
- Sync_GearShift
- GantryHome
- Stop
- Stop_QStop
- Stop_EStop
- Intpl
- Intpl_Linear
- Intpl_Circular
- Intpl_Helical
- Intpl_Spline
- Intpl_Path
- Intpl_PathWithRotation
- Intpl_PathLookahead
- Intpl_OverrideSetup
- Intpl_OverrideSmoothing
- Velocity
- Velocity_OverrideSetup
- ConstLinearVelocity
- Trq
- Trq_OverrideSetup
- DirectControl
- PVT
- ECAM
- SyncCatchUp
- DancerControl

Source pages:
- classwmx3_api_1_1_detail_operation_state.html
- classwmx3_api_1_1_detail_operation_state.html

Enum values:
- wmx3Api::DetailOperationState::Idle
- wmx3Api::DetailOperationState::Pos
- wmx3Api::DetailOperationState::Pos_OverrideSetup
- wmx3Api::DetailOperationState::Pos_WaitingForTrigger
- wmx3Api::DetailOperationState::Jog
- wmx3Api::DetailOperationState::Jog_OverrideSetup
- wmx3Api::DetailOperationState::Home
- wmx3Api::DetailOperationState::Sync
- wmx3Api::DetailOperationState::Sync_PhaseShift
- wmx3Api::DetailOperationState::Sync_GearShift
- wmx3Api::DetailOperationState::GantryHome
- wmx3Api::DetailOperationState::Stop
- wmx3Api::DetailOperationState::Stop_QStop
- wmx3Api::DetailOperationState::Stop_EStop
- wmx3Api::DetailOperationState::Intpl
- wmx3Api::DetailOperationState::Intpl_Linear
- wmx3Api::DetailOperationState::Intpl_Circular
- wmx3Api::DetailOperationState::Intpl_Helical
- wmx3Api::DetailOperationState::Intpl_Spline
- wmx3Api::DetailOperationState::Intpl_Path
- wmx3Api::DetailOperationState::Intpl_PathWithRotation
- wmx3Api::DetailOperationState::Intpl_PathLookahead
- wmx3Api::DetailOperationState::Intpl_OverrideSetup
- wmx3Api::DetailOperationState::Intpl_OverrideSmoothing
- wmx3Api::DetailOperationState::Velocity
- wmx3Api::DetailOperationState::Velocity_OverrideSetup
- wmx3Api::DetailOperationState::ConstLinearVelocity
- wmx3Api::DetailOperationState::Trq
- wmx3Api::DetailOperationState::Trq_OverrideSetup
- wmx3Api::DetailOperationState::DirectControl
- wmx3Api::DetailOperationState::PVT
- wmx3Api::DetailOperationState::ECAM
- wmx3Api::DetailOperationState::SyncCatchUp
- wmx3Api::DetailOperationState::DancerControl

## Overview

This enumerator class enumerates the detailed operation states of axes.

## Enumerator documentation

Enumerator: wmx3Api::DetailOperationState::Idle
Description: The axis is idle and not executing any commands.

Enumerator: wmx3Api::DetailOperationState::Pos
Description: The axis is executing a position command.

Enumerator: wmx3Api::DetailOperationState::Pos_OverrideSetup
Description: The axis is starting an override position command.

Enumerator: wmx3Api::DetailOperationState::Pos_WaitingForTrigger
Description: The axis is waiting for a trigger condition that will start the position command.

Enumerator: wmx3Api::DetailOperationState::Jog
Description: The axis is executing a jog command.

Enumerator: wmx3Api::DetailOperationState::Jog_OverrideSetup
Description: The axis is starting an override jog command.

Enumerator: wmx3Api::DetailOperationState::Home
Description: The axis is executing a homing operation.

Enumerator: wmx3Api::DetailOperationState::Sync
Description: The axis is synchronized to another axis.

Enumerator: wmx3Api::DetailOperationState::Sync_PhaseShift
Description: The axis is executing a sync phase shift.

Enumerator: wmx3Api::DetailOperationState::Sync_GearShift
Description: The axis is executing a sync gear shift.

Enumerator: wmx3Api::DetailOperationState::GantryHome
Description: The axis is executing a gantry homing operation.

Enumerator: wmx3Api::DetailOperationState::Stop
Description: The axis is stopping.

Enumerator: wmx3Api::DetailOperationState::Stop_QStop
Description: The axis is stopping using quick stop.

Enumerator: wmx3Api::DetailOperationState::Stop_EStop
Description: The axis is stopping due to an emergency stop.

Enumerator: wmx3Api::DetailOperationState::Intpl
Description: The axis is executing an interpolation command.

Enumerator: wmx3Api::DetailOperationState::Intpl_Linear
Description: The axis is executing a linear interpolation command.

Enumerator: wmx3Api::DetailOperationState::Intpl_Circular
Description: The axis is executing a circular interpolation command.

Enumerator: wmx3Api::DetailOperationState::Intpl_Helical
Description: The axis is executing a helical interpolation command.

Enumerator: wmx3Api::DetailOperationState::Intpl_Spline
Description: The axis is executing a spline interpolation command.

Enumerator: wmx3Api::DetailOperationState::Intpl_Path
Description: The axis is executing a path interpolation command.

Enumerator: wmx3Api::DetailOperationState::Intpl_PathWithRotation
Description: The axis is executing a path interpolation with rotation command.

Enumerator: wmx3Api::DetailOperationState::Intpl_PathLookahead
Description: The axis is executing a path interpolation with look ahead command.

Enumerator: wmx3Api::DetailOperationState::Intpl_OverrideSetup
Description: The axis is starting an override interpolation command.

Enumerator: wmx3Api::DetailOperationState::Intpl_OverrideSmoothing
Description: The axis is executing transition motion for an override interpolation command.

Enumerator: wmx3Api::DetailOperationState::Velocity
Description: The axis is executing a velocity command.

Enumerator: wmx3Api::DetailOperationState::Velocity_OverrideSetup
Description: The axis is starting an override velocity command.

Enumerator: wmx3Api::DetailOperationState::ConstLinearVelocity
Description: The axis is executing a constant linear velocity command.

Enumerator: wmx3Api::DetailOperationState::Trq
Description: The axis is executing a torque command.

Enumerator: wmx3Api::DetailOperationState::Trq_OverrideSetup
Description: The axis is starting an override torque command.

Enumerator: wmx3Api::DetailOperationState::DirectControl
Description: The axis is operating in direct control mode.

Enumerator: wmx3Api::DetailOperationState::PVT
Description: The axis is executing a PVT command.

Enumerator: wmx3Api::DetailOperationState::ECAM
Description: The axis is synchronized to another axis with ECAM.

Enumerator: wmx3Api::DetailOperationState::SyncCatchUp
Description: The axis is catching up to another axis.

Enumerator: wmx3Api::DetailOperationState::DancerControl
Description: The axis is executing dancer control.
