# wmx3Api::OperationState

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::OperationState
- OperationState
- Idle
- Pos
- Jog
- Home
- Sync
- GantryHome
- Stop
- Intpl
- Velocity
- ConstLinearVelocity
- Trq
- DirectControl
- PVT
- ECAM
- SyncCatchUp
- DancerControl

Source pages:
- classwmx3_api_1_1_operation_state.html
- classwmx3_api_1_1_operation_state.html

Enum values:
- wmx3Api::OperationState::Idle
- wmx3Api::OperationState::Pos
- wmx3Api::OperationState::Jog
- wmx3Api::OperationState::Home
- wmx3Api::OperationState::Sync
- wmx3Api::OperationState::GantryHome
- wmx3Api::OperationState::Stop
- wmx3Api::OperationState::Intpl
- wmx3Api::OperationState::Velocity
- wmx3Api::OperationState::ConstLinearVelocity
- wmx3Api::OperationState::Trq
- wmx3Api::OperationState::DirectControl
- wmx3Api::OperationState::PVT
- wmx3Api::OperationState::ECAM
- wmx3Api::OperationState::SyncCatchUp
- wmx3Api::OperationState::DancerControl

## Overview

This enumerator class enumerates the operation states of axes.

## Enumerator documentation

Enumerator: wmx3Api::OperationState::Idle
Description: The axis is idle and not executing any commands.

Enumerator: wmx3Api::OperationState::Pos
Description: The axis is executing a position command.

Enumerator: wmx3Api::OperationState::Jog
Description: The axis is executing a jog command.

Enumerator: wmx3Api::OperationState::Home
Description: The axis is executing a homing operation.

Enumerator: wmx3Api::OperationState::Sync
Description: The axis is synchronized to another axis.

Enumerator: wmx3Api::OperationState::GantryHome
Description: The axis is executing a gantry homing operation.

Enumerator: wmx3Api::OperationState::Stop
Description: The axis is stopping.

Enumerator: wmx3Api::OperationState::Intpl
Description: The axis is executing an interpolation command.

Enumerator: wmx3Api::OperationState::Velocity
Description: The axis is executing a velocity command.

Enumerator: wmx3Api::OperationState::ConstLinearVelocity
Description: The axis is executing a constant linear velocity command.

Enumerator: wmx3Api::OperationState::Trq
Description: The axis is executing a torque command.

Enumerator: wmx3Api::OperationState::DirectControl
Description: The axis is operating in direct control mode.

Enumerator: wmx3Api::OperationState::PVT
Description: The axis is executing a PVT command.

Enumerator: wmx3Api::OperationState::ECAM
Description: The axis is synchronized to another axis with ECAM.

Enumerator: wmx3Api::OperationState::SyncCatchUp
Description: The axis is catching up to another axis.

Enumerator: wmx3Api::OperationState::DancerControl
Description: The axis is executing dancer control.
