# wmx3Api::CoreMotionEventInput

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::CoreMotionEventInput
- CoreMotionEventInput
- EqualPos
- GreaterPos
- LessPos
- EqualVelocity
- GreaterVelocity
- LessVelocity
- EqualTrq
- GreaterTrq
- LessTrq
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
- GreaterPositionError
- inputFunction
- input

Source pages:
- classwmx3_api_1_1_core_motion_event_input.html
- classwmx3_api_1_1_core_motion_event_input.html
- classwmx3_api_1_1_core_motion_event_input.html
- classwmx3_api_1_1_core_motion_event_input.html

Qualified members:
- wmx3Api::CoreMotionEventInput::inputFunction :: CoreMotionEventInputType inputFunction

Enum values:
- wmx3Api::CoreMotionEventInput::EqualPos
- wmx3Api::CoreMotionEventInput::GreaterPos
- wmx3Api::CoreMotionEventInput::LessPos
- wmx3Api::CoreMotionEventInput::EqualVelocity
- wmx3Api::CoreMotionEventInput::GreaterVelocity
- wmx3Api::CoreMotionEventInput::LessVelocity
- wmx3Api::CoreMotionEventInput::EqualTrq
- wmx3Api::CoreMotionEventInput::GreaterTrq
- wmx3Api::CoreMotionEventInput::LessTrq
- wmx3Api::CoreMotionEventInput::OpState
- wmx3Api::CoreMotionEventInput::AxisCmdMode
- wmx3Api::CoreMotionEventInput::InPos
- wmx3Api::CoreMotionEventInput::PosSET
- wmx3Api::CoreMotionEventInput::DelayedPosSET
- wmx3Api::CoreMotionEventInput::CommandDistributedEnd
- wmx3Api::CoreMotionEventInput::RemainingTime
- wmx3Api::CoreMotionEventInput::RemainingDistance
- wmx3Api::CoreMotionEventInput::CompletedTime
- wmx3Api::CoreMotionEventInput::CompletedDistance
- wmx3Api::CoreMotionEventInput::DistanceToTarget
- wmx3Api::CoreMotionEventInput::GreaterPositionError

## Overview

This class defines event input functions that can be processed by the CoreMotion module. Also see Core Motion Inputs .

Inheritance diagram for CoreMotionEventInput:

Nested types:
- InputFunctionArguments

## Data members

Data member: union InputFunctionArguments
Description: This union defines the structs containing arguments for each input function. More...

Data member: CoreMotionEventInputType inputFunction
Description: Specifies the event input function.

Data member: union wmx3Api::CoreMotionEventInput::InputFunctionArguments input
Description: Specifies the arguments for the event input function.

## Enumerator documentation

Part: 1/2

Enumerator: wmx3Api::CoreMotionEventInput::EqualPos
Description: The input function monitors the position command ( Pos Cmd ) or the position feedback ( Actual Pos ) of an axis. When the axis is within 0.5 user units of the specified position, or travels through the specified position in
either direction, the event triggers. The parameters for this input function are specified in the EqualPos structure of input .

Enumerator: wmx3Api::CoreMotionEventInput::GreaterPos
Description: The input function monitors the position command ( Pos Cmd ) or the position feedback ( Actual Pos ) of an axis. When the axis position is greater than the specified position, the event triggers. The parameters for this input
function are specified in the GreaterPos structure of input .

Enumerator: wmx3Api::CoreMotionEventInput::LessPos
Description: The input function monitors the position command ( Pos Cmd ) or the position feedback ( Actual Pos ) of an axis. When the axis position is less than the specified position, the event triggers. The parameters for this input
function are specified in the LessPos structure of input .

Enumerator: wmx3Api::CoreMotionEventInput::EqualVelocity
Description: This input function monitors the velocity command ( Velocity Cmd ) or the velocity feedback ( Actual Velocity ) of an axis. When the axis is within 0.5 user units per second of the specified velocity, accelerates from a
velocity lower than the specified velocity to a velocity higher than the specified velocity, or decelerates from a velocity higher than the specified velocity to a velocity lower than the specified velocity, the event triggers. The
parameters for this input function are specified in the EqualVelocity structure of input .

Enumerator: wmx3Api::CoreMotionEventInput::GreaterVelocity
Description: This input function monitors the velocity command ( Velocity Cmd ) or the velocity feedback ( Actual Velocity ) of an axis. When the axis velocity is greater than the specified velocity, the event triggers. The parameters for
this input function are specified in the GreaterVelocity structure of input .

Enumerator: wmx3Api::CoreMotionEventInput::LessVelocity
Description: This input function monitors the velocity command ( Velocity Cmd ) or the velocity feedback ( Actual Velocity ) of an axis. When the axis velocity is less than the specified velocity, the event triggers. The parameters for this
input function are specified in the LessVelocity structure of input .

Enumerator: wmx3Api::CoreMotionEventInput::EqualTrq
Description: This input function monitors the torque feedback ( Actual Torque ) of an axis. When the axis torque is within 0.05% of the specified torque value (the torque resolution is 0.1%), increases from a torque lower than the specified
torque to a torque higher than the specified torque, or decreases from a torque higher than the specified torque to a torque lower than the specified torque, the event triggers. The parameters for this input function are specified in the
EqualTrq structure of input .

Enumerator: wmx3Api::CoreMotionEventInput::GreaterTrq
Description: This input function monitors the torque feedback ( Actual Torque ) of an axis. When the axis torque is greater than the specified torque value, the event triggers. The parameters for this input function are specified in the
GreaterTrq structure of input .

Enumerator: wmx3Api::CoreMotionEventInput::LessTrq
Description: This input function monitors the torque feedback ( Actual Torque ) of an axis. When the axis torque is less than the specified torque value, the event triggers. The parameters for this input function are specified in the
LessTrq structure of input .

Enumerator: wmx3Api::CoreMotionEventInput::OpState
Description: This input function monitors the operation state ( Op State ) of an axis. When the operation state of the axis is the equal to the specified operation state, the event triggers. The parameters for this input function are
specified in the OpState structure of input .

Enumerator: wmx3Api::CoreMotionEventInput::AxisCmdMode
Description: This input function monitors the axis command mode ( Axis Command Mode ) of an axis. When the axis command mode of the axis is equal to the specified axis command mode, the event triggers. The parameters for this input function
are specified in the AxisCmdMode structure of input .

Enumerator: wmx3Api::CoreMotionEventInput::InPos
Description: This input function monitors the in position signal ( In Pos , In Pos 2 , etc.) of an axis. When the in position signal is 1, the event triggers. The parameters for this input function are specified in the InPos structure of
input .

Enumerator: wmx3Api::CoreMotionEventInput::PosSET
Description: This input function monitors the position set signal ( Pos Set ) of an axis. When the position set signal is 1, the event triggers. The parameters for this input function are specified in the PosSET structure of input .

Enumerator: wmx3Api::CoreMotionEventInput::DelayedPosSET
Description: This input function monitors the delayed position set signal ( Delayed Pos Set ) of an axis. When the delayed position set signal is 1, the event triggers. The parameters for this input function are specified in the
DelayedPosSET structure of input .

Part: 2/2

Enumerator: wmx3Api::CoreMotionEventInput::CommandDistributedEnd
Description: This input function monitors the command distribution end signal ( Cmd Distribution End ) of an axis. When the command distribution end signal is 1, the event triggers. The parameters for this input function are specified in
the CommandDistributedEnd structure of input .

Enumerator: wmx3Api::CoreMotionEventInput::RemainingTime
Description: This input function evaluates the same condition as the RemainingTime trigger motion. If the remaining time until the motion command completes is less than or equal to the specified value, or if the axis is not executing a
motion command, the event triggers. The parameters for this input function are specified in the RemainingTime structure of input .

Enumerator: wmx3Api::CoreMotionEventInput::RemainingDistance
Description: This input function evaluates the same condition as the RemainingDistance trigger motion. If the remaining distance until the motion command completes is less than or equal to the specified value, or if the axis is not
executing a motion command, the event triggers. The parameters for this input function are specified in the RemainingDistance structure of input .

Enumerator: wmx3Api::CoreMotionEventInput::CompletedTime
Description: This input function evaluates the same condition as the CompletedTime trigger motion. If the elapsed time of the current motion command is greater than or equal to the specified value, or if the axis is not executing a motion
command, the event triggers. The parameters for this input function are specified in the CompletedTime structure of input .

Enumerator: wmx3Api::CoreMotionEventInput::CompletedDistance
Description: This input function evaluates the same condition as the CompletedDistance trigger motion. If the distance traveled by the current motion command is greater than or equal to the specified value, or if the axis is not executing a
motion command, the event triggers. The parameters for this input function are specified in the CompletedDistance structure of input .

Enumerator: wmx3Api::CoreMotionEventInput::DistanceToTarget
Description: This input function evaluates the same condition as the DistanceToTarget trigger motion. If the distance from the current position of a motion command to the target position is less than or equal to the specified value, or if
the axis is not executing a motion command, the event triggers. The parameters for this input function are specified in the DistanceToTarget structure of input .

Enumerator: wmx3Api::CoreMotionEventInput::GreaterPositionError
Description: The input function monitors the position error of an axis. When the axis position error is greater than the specified position error, the event triggers. The parameters for this input function are specified in the
GreaterPositionError structure of input .
