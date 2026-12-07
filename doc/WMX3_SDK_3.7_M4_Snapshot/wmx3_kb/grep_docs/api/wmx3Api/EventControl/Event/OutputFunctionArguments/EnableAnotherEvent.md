# wmx3Api::EventControl::Event::OutputFunctionArguments::EnableAnotherEvent

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventControl::Event::OutputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::Event::OutputFunctionArguments::EnableAnotherEvent
- EnableAnotherEvent
- EventControl_Event_OutputFunctionArguments_EnableAnotherEvent
- EventControl::Event::OutputFunctionArguments::EnableAnotherEvent
- eventID
- invert
- singleShot
- disableAfterActivate
- setOffState

Source pages:
- structwmx3_api_1_1_event_control_1_1_event_1_1_output_function_arguments_1_1_enable_another_event.html
- structwmx3_api_1_1_event_control_1_1_event_1_1_output_function_arguments_1_1_enable_another_event.html

Qualified members:
- wmx3Api::EventControl::Event::OutputFunctionArguments::EnableAnotherEvent::eventID :: unsigned int eventID
- wmx3Api::EventControl::Event::OutputFunctionArguments::EnableAnotherEvent::invert :: unsigned char invert
- wmx3Api::EventControl::Event::OutputFunctionArguments::EnableAnotherEvent::singleShot :: unsigned char singleShot
- wmx3Api::EventControl::Event::OutputFunctionArguments::EnableAnotherEvent::disableAfterActivate :: unsigned char disableAfterActivate
- wmx3Api::EventControl::Event::OutputFunctionArguments::EnableAnotherEvent::setOffState :: unsigned char setOffState

## Overview

This structure contains arguments for the EnableAnotherEvent output function type.

## Data members

Data member: unsigned int eventID
Description: The event ID of the event to enable or disable.

Data member: unsigned char invert
Description: If set to 1, the specified event is disabled when this event is triggered. If set to 0, the specified event is enabled normally.

Data member: unsigned char singleShot
Description: If set to 1, the output function is single shot, and the entire event will be deleted after the output function is executed. If set to 0, the event is not deleted after the output function is executed, and may be triggered
again.

Data member: unsigned char disableAfterActivate
Description: If set to 1, the event will be disabled after the output function is executed. The event is not deleted, and it may be enabled again using the EnableEvent API function. If set to 0, the event remains enabled after the output
function is executed.

Data member: unsigned char setOffState
Description: If set to 1, the specified event is disabled when the input function is FALSE (i.e. when the event is not triggered), in addition to the specified event being enabled when the input function is TRUE (i.e. when the event is
triggered). Once the specified event is disabled this way, this event output function will not disable it again until the input function becomes TRUE and then FALSE again (so the event enabled state may be overwritten by other functions).
If the invert parameter is set to 1, the specified evevnt will be enabled when the input function is FALSE and disabled when the input function is TRUE. If this parameter is set to 0, the specified event will only be enabled when this event
is triggered.
