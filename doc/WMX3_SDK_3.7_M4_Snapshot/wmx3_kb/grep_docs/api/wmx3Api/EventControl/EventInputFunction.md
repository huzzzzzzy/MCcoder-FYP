# wmx3Api::EventControl::EventInputFunction

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::EventInputFunction
- EventInputFunction
- EventControl_EventInputFunction
- EventControl::EventInputFunction
- None
- IOBit
- NotIOBit
- OrIOBit
- AndIOBit
- XorIOBit
- NandIOBit
- NorIOBit
- XnorIOBit
- DelayIOBit
- MBit
- NotMBit
- OrMBit
- AndMBit
- XorMBit
- NandMBit
- NorMBit
- XnorMBit
- DelayMBit
- AnotherEvent
- DelayAnotherEvent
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
- PosSET
- DelayedPosSET
- CommandDistributedEnd
- RemainingTime
- RemainingDistance
- CompletedTime
- CompletedDistance

Source pages:
- classwmx3_api_1_1_event_control_1_1_event_input_function.html
- classwmx3_api_1_1_event_control_1_1_event_input_function.html
- classwmx3_api_1_1_event_control_1_1_event_input_function.html
- classwmx3_api_1_1_event_control_1_1_event_input_function.html

Enum values:
- wmx3Api::EventControl::EventInputFunction::None
- wmx3Api::EventControl::EventInputFunction::IOBit
- wmx3Api::EventControl::EventInputFunction::NotIOBit
- wmx3Api::EventControl::EventInputFunction::OrIOBit
- wmx3Api::EventControl::EventInputFunction::AndIOBit
- wmx3Api::EventControl::EventInputFunction::XorIOBit
- wmx3Api::EventControl::EventInputFunction::NandIOBit
- wmx3Api::EventControl::EventInputFunction::NorIOBit
- wmx3Api::EventControl::EventInputFunction::XnorIOBit
- wmx3Api::EventControl::EventInputFunction::DelayIOBit
- wmx3Api::EventControl::EventInputFunction::MBit
- wmx3Api::EventControl::EventInputFunction::NotMBit
- wmx3Api::EventControl::EventInputFunction::OrMBit
- wmx3Api::EventControl::EventInputFunction::AndMBit
- wmx3Api::EventControl::EventInputFunction::XorMBit
- wmx3Api::EventControl::EventInputFunction::NandMBit
- wmx3Api::EventControl::EventInputFunction::NorMBit
- wmx3Api::EventControl::EventInputFunction::XnorMBit
- wmx3Api::EventControl::EventInputFunction::DelayMBit
- wmx3Api::EventControl::EventInputFunction::AnotherEvent
- wmx3Api::EventControl::EventInputFunction::DelayAnotherEvent
- wmx3Api::EventControl::EventInputFunction::EqualPos
- wmx3Api::EventControl::EventInputFunction::GreaterPos
- wmx3Api::EventControl::EventInputFunction::LessPos
- wmx3Api::EventControl::EventInputFunction::EqualVelocity
- wmx3Api::EventControl::EventInputFunction::GreaterVelocity
- wmx3Api::EventControl::EventInputFunction::LessVelocity
- wmx3Api::EventControl::EventInputFunction::EqualTrq
- wmx3Api::EventControl::EventInputFunction::GreaterTrq
- wmx3Api::EventControl::EventInputFunction::LessTrq
- wmx3Api::EventControl::EventInputFunction::OpState
- wmx3Api::EventControl::EventInputFunction::PosSET
- wmx3Api::EventControl::EventInputFunction::DelayedPosSET
- wmx3Api::EventControl::EventInputFunction::CommandDistributedEnd
- wmx3Api::EventControl::EventInputFunction::RemainingTime
- wmx3Api::EventControl::EventInputFunction::RemainingDistance
- wmx3Api::EventControl::EventInputFunction::CompletedTime
- wmx3Api::EventControl::EventInputFunction::CompletedDistance

## Overview

This enumerator class enumerates the input functions of events. The input function determines the condition at which the event is triggered. This class is deprecated and will be removed in a future version. Use the EventInput class and its
inherited classes instead.

## Enumerator documentation

Part: 1/3

Enumerator: wmx3Api::EventControl::EventInputFunction::None
Description: The input function never triggers the event output. The output is always 0.

Enumerator: wmx3Api::EventControl::EventInputFunction::IOBit
Description: The input function triggers the event output when the specified I/O bit is 1. This input function uses the parameters in the IOBit structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::NotIOBit
Description: The input function triggers the event output when the specified I/O bit is 0. This input function uses the parameters in the NotIOBit structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::OrIOBit
Description: The input function triggers the event output when either of the two specified I/O bits is 1. This input function uses the parameters in the OrIOBit structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::AndIOBit
Description: The input function triggers the event output when both of the two specified I/O bits are 1. This input function uses the parameters in the AndIOBit structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::XorIOBit
Description: The input function triggers the event output when one but not both of the specified I/O bits is 1 (this input function implements an exclusive-or logic). This input function uses the parameters in the XorIOBit structure of
Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::NandIOBit
Description: The input function triggers the event output when not both of the two specified I/O bits are 1. This input function uses the parameters in the NandIOBit structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::NorIOBit
Description: The input function triggers the event output when neither of the two specified I/O bits is 1. This input function uses the parameters in the NorIOBit structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::XnorIOBit
Description: The input function triggers the event output when both of the specified I/O bits are 1 or both of the specified I/O bits are 0 (this input function implements a not exclusive-or logic). This input function uses the parameters
in the XnorIOBit structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::DelayIOBit
Description: The input function triggers the event output after the specified I/O bit remains continuously 1 for the specified period of time. This input function uses the parameters in the DelayIOBit structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::MBit
Description: The input function triggers the event output when the specified user memory bit is 1. This input function uses the parameters in the MBit structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::NotMBit
Description: The input function triggers the event output when the specified user memory bit is 0. This input function uses the parameters in the NotMBit structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::OrMBit
Description: The input function triggers the event output when either of the two specified user memory bits is 1. This input function uses the parameters in the OrMBit structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::AndMBit
Description: The input function triggers the event output when both of the two specified user memory bits are 1. This input function uses the parameters in the AndMBit structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::XorMBit
Description: The input function triggers the event output when one but not both of the specified user memory bits is 1 (this input function implements an exclusive-or logic). This input function uses the parameters in the XorMBit structure
of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::NandMBit
Description: The input function triggers the event output when not both of the two specified user memory bits are 1. This input function uses the parameters in the NandMBit structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::NorMBit
Description: The input function triggers the event output when neither of the two specified user memory bits is 1. This input function uses the parameters in the NorMBit structure of Event .

Part: 2/3

Enumerator: wmx3Api::EventControl::EventInputFunction::XnorMBit
Description: The input function triggers the event output when both of the specified user memory bits are 1 or both of the specified user memory bits are 0 (this input function implements a not exclusive-or logic). This input function uses
the parameters in the XnorMBit structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::DelayMBit
Description: The input function triggers the event output after the specified user memory bit remains continuously 1 for the specified period of time. This input function uses the parameters in the DelayMBit structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::AnotherEvent
Description: The input function triggers the event output when another event triggers. This input function will have almost the same effect as if the input function is set to the same values as the input function of the other event. This
input function uses the parameters in the AnotherEvent structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::DelayAnotherEvent
Description: The input function triggers the event output after the input function of another event remains continuously TRUE for the specified time period. This input function uses the parameters in the DelayAnotherEvent structure of Event
.

Enumerator: wmx3Api::EventControl::EventInputFunction::EqualPos
Description: The input function monitors the position command ( Pos Cmd ) or the position feedback ( Actual Pos ) of an axis (depending on the parameters). When the axis is within 0.5 user unit of the specified position, or travels through
the specified position in either direction, the event output will be triggered. This input function uses the parameters in the EqualPos structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::GreaterPos
Description: The input function monitors the position command ( Pos Cmd ) or the position feedback ( Actual Pos ) of an axis (depending on the parameters). When the axis position is greater than the specified position, the event output will
be triggered. This input function uses the parameters in the GreaterPos structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::LessPos
Description: The input function monitors the position command ( Pos Cmd ) or the position feedback ( Actual Pos ) of an axis (depending on the parameters). When the axis position is less than the specified position, the event output will be
triggered. This input function uses the parameters in the LessPos structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::EqualVelocity
Description: This input function monitors the velocity command ( Velocity Cmd ) or the velocity feedback ( Actual Velocity ) of an axis (depending on the parameters). When the axis is within 0.5 user units per second of the specified
velocity, accelerates from a velocity lower than the specified velocity to a velocity higher than the specified velocity, or decelerates from a velocity higher than the specified velocity to a velocity lower than the specified velocity, the
event output will be triggered. This input function uses the parameters in the EqualVelocity structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::GreaterVelocity
Description: This input function monitors the velocity command ( Velocity Cmd ) or the velocity feedback ( Actual Velocity ) of an axis (depending on the parameters). When the axis velocity is greater than the specified velocity, the event
output will be triggered. This input function uses the parameters in the GreaterVelocity structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::LessVelocity
Description: This input function monitors the velocity command ( Velocity Cmd ) or the velocity feedback ( Actual Velocity ) of an axis (depending on the parameters). When the axis velocity is less than the specified velocity, the event
output will be triggered. This input function uses the parameters in the LessVelocity structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::EqualTrq
Description: This input function monitors the torque feedback ( Actual Torque ) of an axis. When the axis torque is within 0.05% of the specified torque value (the torque resolution is 0.1%), increases from a torque lower than the specified
torque to a torque higher than the specified torque, or decreases from a torque higher than the specified torque to a torque lower than the specified torque, the event output will be triggered. This input function uses the parameters in the
EqualTrq structure of Event .

Part: 3/3

Enumerator: wmx3Api::EventControl::EventInputFunction::GreaterTrq
Description: This input function monitors the torque feedback ( Actual Torque ) of an axis. When the axis torque is greater than the specified torque value, the event output will be triggered. This input function uses the parameters in the
GreaterTrq structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::LessTrq
Description: This input function monitors the torque feedback ( Actual Torque ) of an axis. When the axis torque is less than the specified torque value, the event output will be triggered. This input function uses the parameters in the
LessTrq structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::OpState
Description: This input function monitors the operation state ( Op State ) of an axis. When the operation state of the axis is the same as the specified operation state, the event output will be triggered. This input function uses the
parameters in the OpState structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::PosSET
Description: This input function monitors the position set ( Pos Set ) signal of an axis. When the position set signal is 1, the event output will be triggered. This input function uses the parameters in the PosSET structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::DelayedPosSET
Description: This input function monitors the delayed position set ( Delayed Pos Set signal of an axis. When the delayed position set signal is 1, the event output will be triggered. This input function uses the parameters in the
DelayedPosSET structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::CommandDistributedEnd
Description: This input function monitors the command distribution end ( Cmd Distribution End ) signal of an axis. When the command distribution end signal is 1, the event output will be triggered. This input function uses the parameters in
the CommandDistributedEnd structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::RemainingTime
Description: This input function monitors the remaining time ( Profile Remaining Milliseconds ) for the position command of an axis. If the remaining time until the position command completes is less than or equal to the specified value, or
if the axis is not executing a position command, the event output will be triggered. This input function uses the parameters in the RemainingTime structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::RemainingDistance
Description: This input function monitors the remaining distance ( Profile Remaining Distance ) for the position command of an axis. If the remaining distance until the position command completes is less than or equal to the specified
value, or if the axis is not executing a position command, the event output will be triggered. This input function uses the parameters in the RemainingDistance structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::CompletedTime
Description: This input function monitors the completed time ( Profile Completed Milliseconds ) for the position command of an axis. If the elapsed time of the current position command is greater than or equal to the specified value, or the
axis is not executing a position command, the event output will be triggered. This input function uses the parameters in the CompletedTime structure of Event .

Enumerator: wmx3Api::EventControl::EventInputFunction::CompletedDistance
Description: This input function monitors the completed distance ( Profile Completed Distance ) for the position command of an axis. If the distance traveled by the current position command is greater than or equal to the specified value,
or if the axis is not executing a position command, the event output will be triggered. This input function uses the parameters in the CompletedDistance structure of Event .
