# wmx3Api::EventControl::EventOutputFunction

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::EventOutputFunction
- EventOutputFunction
- EventControl_EventOutputFunction
- EventControl::EventOutputFunction
- None
- SetIOOutBit
- SetMBit
- EnableAnotherEvent
- StopSingleAxis
- StartSinglePos
- StartSingleMov
- StartMultiplePos
- StartMultipleMov
- LinearIntplPos
- LinearIntplMov
- StartAPIBuffer
- ExecQuickStopSingleAxis
- OverrideVelSingleAxis
- ExecEStop
- TriggerFlightRecorder
- ResetFlightRecorder

Source pages:
- classwmx3_api_1_1_event_control_1_1_event_output_function.html
- classwmx3_api_1_1_event_control_1_1_event_output_function.html
- classwmx3_api_1_1_event_control_1_1_event_output_function.html

Enum values:
- wmx3Api::EventControl::EventOutputFunction::None
- wmx3Api::EventControl::EventOutputFunction::SetIOOutBit
- wmx3Api::EventControl::EventOutputFunction::SetMBit
- wmx3Api::EventControl::EventOutputFunction::EnableAnotherEvent
- wmx3Api::EventControl::EventOutputFunction::StopSingleAxis
- wmx3Api::EventControl::EventOutputFunction::StartSinglePos
- wmx3Api::EventControl::EventOutputFunction::StartSingleMov
- wmx3Api::EventControl::EventOutputFunction::StartMultiplePos
- wmx3Api::EventControl::EventOutputFunction::StartMultipleMov
- wmx3Api::EventControl::EventOutputFunction::LinearIntplPos
- wmx3Api::EventControl::EventOutputFunction::LinearIntplMov
- wmx3Api::EventControl::EventOutputFunction::StartAPIBuffer
- wmx3Api::EventControl::EventOutputFunction::ExecQuickStopSingleAxis
- wmx3Api::EventControl::EventOutputFunction::OverrideVelSingleAxis
- wmx3Api::EventControl::EventOutputFunction::ExecEStop
- wmx3Api::EventControl::EventOutputFunction::TriggerFlightRecorder
- wmx3Api::EventControl::EventOutputFunction::ResetFlightRecorder

## Overview

This enumerator class enumerates the output functions of events. The output function determines the action that is executed when the event is triggered. This class is deprecated and will be removed in a future version. Use the EventOutput
class and its inherited classes instead.

## Enumerator documentation

Part: 1/2

Enumerator: wmx3Api::EventControl::EventOutputFunction::None
Description: No action is executed when the event is triggered.

Enumerator: wmx3Api::EventControl::EventOutputFunction::SetIOOutBit
Description: This output function sets an I/O output bit to 1 when the input function triggers. If the I/O output bit is changed by another function, this output function will not overwrite the value of the I/O output bit until the input
function becomes FALSE, and then TRUE again (see the discussion at Triggering Events ). This output function uses the parameters in the SetIOOutBit structure of Event .

Enumerator: wmx3Api::EventControl::EventOutputFunction::SetMBit
Description: This output function sets a user memory output bit to 1 when the input function triggers. If the user memory bit is changed by another function, this output function will not overwrite the value of the user memory bit until the
input function becomes FALSE, and then TRUE again (see the discussion at Triggering Events ). This output function uses the parameters in the SetMBit structure of Event .

Enumerator: wmx3Api::EventControl::EventOutputFunction::EnableAnotherEvent
Description: This output function sets the enabled state of another event to enabled when the input function of this event triggers. If the enabled state of the specified event is changed by another function, this output function will not
overwrite the enabled state of the specified event until the input function becomes FALSE, and then TRUE again (see the discussion at Triggering Events ). This output function uses the parameters in the EnableAnotherEvent structure of Event
.

Enumerator: wmx3Api::EventControl::EventOutputFunction::StopSingleAxis
Description: This output function stops the motion of a single axis when the input function triggers. This function can operate on axes in Position mode and Velocity mode. This output function uses the parameters in the StopSingleAxis
structure of Event .

Enumerator: wmx3Api::EventControl::EventOutputFunction::StartSinglePos
Description: This output function starts an absolute position motion for a single axis when the input function triggers. This output function uses the parameters in the StartSinglePos structure of Event .

Enumerator: wmx3Api::EventControl::EventOutputFunction::StartSingleMov
Description: This output function starts a relative position motion for a single axis when the input function triggers. This output function uses the parameters in the StartSingleMov structure of Event .

Enumerator: wmx3Api::EventControl::EventOutputFunction::StartMultiplePos
Description: This output function starts absolute position motions for multiple axes when the input function triggers. This output function uses the parameters in the StartMultiplePos structure of Event .

Enumerator: wmx3Api::EventControl::EventOutputFunction::StartMultipleMov
Description: This output function starts relative position motions for multiple axes when the input function triggers. This output function uses the parameters in the StartMultipleMov structure of Event .

Enumerator: wmx3Api::EventControl::EventOutputFunction::LinearIntplPos
Description: This output function starts an absolute linear interpolation motion when the input function triggers. This output function uses the parameters in the LinearIntplPos structure of Event .

Enumerator: wmx3Api::EventControl::EventOutputFunction::LinearIntplMov
Description: This output function starts a relative linear interpolation motion when the input function triggers. This output function uses the parameters in the LinearIntplMov structure of Event .

Enumerator: wmx3Api::EventControl::EventOutputFunction::StartAPIBuffer
Description: This output function starts the execution of an API buffer when the input function triggers. This output function uses the parameters in the StartAPIBuffer structure of Event .

Enumerator: wmx3Api::EventControl::EventOutputFunction::ExecQuickStopSingleAxis
Description: This output function stops the motion of a single axis using the quick stop deceleration ( Quick Stop Dec ) when the input function triggers. This output function uses the parameters in the ExecQuickStopSingleAxis structure of
Event .

Enumerator: wmx3Api::EventControl::EventOutputFunction::OverrideVelSingleAxis
Description: This output function overrides the velocity of a single axis executing motion when the input function triggers. This output function uses the parameters in the OverrideVelSingleAxis structure of Event .

Enumerator: wmx3Api::EventControl::EventOutputFunction::ExecEStop
Description: This output function triggers an emergency stop when the input function triggers. This output function uses the parameters in the ExecEStop structure of Event .

Enumerator: wmx3Api::EventControl::EventOutputFunction::TriggerFlightRecorder
Description: This output function triggers the flight recorder to write the flight recorder data to file when the input function triggers. This output function uses the parameters in the TriggerFlightRecorder structure of Event .

Part: 2/2

Enumerator: wmx3Api::EventControl::EventOutputFunction::ResetFlightRecorder
Description: This output function resets the flight recorder so that it may be triggered again when the input function triggers. This output function uses the parameters in the ResetFlightRecorder structure of Event .
