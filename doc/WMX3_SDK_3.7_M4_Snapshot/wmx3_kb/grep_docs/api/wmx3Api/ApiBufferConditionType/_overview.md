# wmx3Api::ApiBufferConditionType

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBufferConditionType
- ApiBufferConditionType
- NeverTrue
- AlwaysTrue
- IOInput
- IOOutput
- UserMemory
- MinimumTrq
- OpState
- AxisCmdMode
- InPos
- PosSET
- DelayedPosSET
- CommandDistributedEnd
- RemainingTime
- RemainingDistance
- CompletedTime
- CompletedDistance
- DistanceToTarget
- DecelerationStarted
- AxisIdle
- MotionStarted
- MotionStartedOverrideReady
- Event

Source pages:
- classwmx3_api_1_1_api_buffer_condition_type.html
- classwmx3_api_1_1_api_buffer_condition_type.html
- classwmx3_api_1_1_api_buffer_condition_type.html

Enum values:
- wmx3Api::ApiBufferConditionType::NeverTrue
- wmx3Api::ApiBufferConditionType::AlwaysTrue
- wmx3Api::ApiBufferConditionType::IOInput
- wmx3Api::ApiBufferConditionType::IOOutput
- wmx3Api::ApiBufferConditionType::UserMemory
- wmx3Api::ApiBufferConditionType::MinimumTrq
- wmx3Api::ApiBufferConditionType::OpState
- wmx3Api::ApiBufferConditionType::AxisCmdMode
- wmx3Api::ApiBufferConditionType::InPos
- wmx3Api::ApiBufferConditionType::PosSET
- wmx3Api::ApiBufferConditionType::DelayedPosSET
- wmx3Api::ApiBufferConditionType::CommandDistributedEnd
- wmx3Api::ApiBufferConditionType::RemainingTime
- wmx3Api::ApiBufferConditionType::RemainingDistance
- wmx3Api::ApiBufferConditionType::CompletedTime
- wmx3Api::ApiBufferConditionType::CompletedDistance
- wmx3Api::ApiBufferConditionType::DistanceToTarget
- wmx3Api::ApiBufferConditionType::DecelerationStarted
- wmx3Api::ApiBufferConditionType::AxisIdle
- wmx3Api::ApiBufferConditionType::MotionStarted
- wmx3Api::ApiBufferConditionType::MotionStartedOverrideReady
- wmx3Api::ApiBufferConditionType::Event

## Overview

This enumerator class enumerates the condition types for flow conditions in the API buffer channel. Flow conditions can control the execution sequence of the API buffer.

## Enumerator documentation

Part: 1/2

Enumerator: wmx3Api::ApiBufferConditionType::NeverTrue
Description: The condition always evaluates to FALSE.

Enumerator: wmx3Api::ApiBufferConditionType::AlwaysTrue
Description: The condition always evaluates to TRUE.

Enumerator: wmx3Api::ApiBufferConditionType::IOInput
Description: The condition evaluates to TRUE if an I/O input bit is equal to a particular value. Arguments for this condition are in struct IOInput .

Enumerator: wmx3Api::ApiBufferConditionType::IOOutput
Description: The condition evaluates to TRUE if an I/O output bit is equal to a particular value. Arguments for this condition are in struct IOOutput .

Enumerator: wmx3Api::ApiBufferConditionType::UserMemory
Description: The condition evaluates to TRUE if a user memory bit is equal to a particular value. Arguments for this condition are in struct UserMemory .

Enumerator: wmx3Api::ApiBufferConditionType::MinimumTrq
Description: The condition evaluates to TRUE if the absolute value of the torque feedback is greater than the specified value. The torque feedback is contained in the Actual Torque status. Arguments for this condition are in struct
MinimumTrq .

Enumerator: wmx3Api::ApiBufferConditionType::OpState
Description: The condition evaluates to TRUE if the specified axis is in the specified OperationState . The operation state is contained in the Op State status. Arguments for this condition are in struct OpState .

Enumerator: wmx3Api::ApiBufferConditionType::AxisCmdMode
Description: The condition evaluates to TRUE if the specified axis is in the specified AxisCommandMode . The axis command mode is contained in the Axis Command Mode status. Arguments for this condition are in struct AxisCmdMode .

Enumerator: wmx3Api::ApiBufferConditionType::InPos
Description: The condition evaluates to TRUE if the In Position status is TRUE. (Depending on the arguments, this condition can check the In Pos 2 , In Pos 3 , In Pos 4 , or In Pos 5 status instead.) Arguments for this condition are in
struct InPos .

Enumerator: wmx3Api::ApiBufferConditionType::PosSET
Description: The condition evaluates to TRUE if the Pos Set status is TRUE. Arguments for this condition are in struct PosSET .

Enumerator: wmx3Api::ApiBufferConditionType::DelayedPosSET
Description: The condition evaluates to TRUE if the Delayed Pos Set status is TRUE. Arguments for this condition are in struct DelayedPosSET .

Enumerator: wmx3Api::ApiBufferConditionType::CommandDistributedEnd
Description: The condition evaluates to TRUE if the Cmd Distribution End status is TRUE. Arguments for this condition are in struct CommandDistributedEnd .

Enumerator: wmx3Api::ApiBufferConditionType::RemainingTime
Description: The condition evaluates to TRUE if the remaining time of a motion is less than the specified value. The evaluation of this condition is the same as the RemainingTime trigger type. See Remaining Time . Arguments for this
condition are in struct RemainingTime .

Enumerator: wmx3Api::ApiBufferConditionType::RemainingDistance
Description: The condition evaluates to TRUE if the remaining distance of a motion is less than the specified value. The evaluation of this condition is the same as the RemainingDistance trigger type. See Remaining Distance . Arguments for
this condition are in struct RemainingDistance .

Enumerator: wmx3Api::ApiBufferConditionType::CompletedTime
Description: The condition evaluates to TRUE if the elapsed time of a motion is greater than the specified value. The evaluation of this condition is the same as the CompletedTime trigger type. See Completed Time . Arguments for this
condition are in struct CompletedTime .

Enumerator: wmx3Api::ApiBufferConditionType::CompletedDistance
Description: The condition evaluates to TRUE if the completed distance of a motion is greater than the specified value. The evaluation of this condition is the same as the CompletedDistance trigger type. See Completed Distance . Arguments
for this condition are in struct CompletedDistance .

Enumerator: wmx3Api::ApiBufferConditionType::DistanceToTarget
Description: The condition evaluates to TRUE if the distance to the target position of a motion is less than the specified value. The evaluation of this condition is the same as the DistanceToTarget trigger type. Arguments for this
condition are in struct DistanceToTarget . See Distance to Target .

Enumerator: wmx3Api::ApiBufferConditionType::DecelerationStarted
Description: The condition evaluates to TRUE if the deceleration part of the motion has started for the specified axis. Arguments for this condition are in struct DecelerationStarted .

Enumerator: wmx3Api::ApiBufferConditionType::AxisIdle
Description: The condition evaluates to TRUE if all axes in the specified set of axes are in the Idle operation state. Arguments for this condition are in struct AxisIdle .

Part: 2/2

Enumerator: wmx3Api::ApiBufferConditionType::MotionStarted
Description: The condition evaluates to TRUE if the specified axis is executing motion or is in the Idle operation state. If the axis is executing a trigger motion (including override trigger motion), this condition will evaluate to FALSE
until the trigger condition is satisfied. Arguments for this condition are in struct MotionStarted .

Enumerator: wmx3Api::ApiBufferConditionType::MotionStartedOverrideReady
Description: This condition evaluates to TRUE with the same logic as the MotionStarted API buffer condition type, except it will also evaluate to FALSE while the axis is unable to execute an override motion. For most types of motion,
override motion can be executed any time after the motion starts. However, when a linear or circular interpolation override is executed, another override can only be executed after the smoothing or blending segment is finished (depending on
the Linear Intpl Override Type and Circular Intpl Override Type parameters). When executing multiple linear or circular interpolations in sequence, this API buffer condition type may be preferable to MotionStarted . If the axis is executing
motion that does not support overrides, this condition evaluates in the same way as the MotionStarted API buffer condition type. Arguments for this condition are in struct MotionStartedOverrideReady .

Enumerator: wmx3Api::ApiBufferConditionType::Event
Description: The condition evaluates to TRUE if the input function of an event is TRUE. Arguments for this condition are in struct Event .
