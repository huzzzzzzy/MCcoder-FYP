# wmx3Api::EventApiEventOutput::OutputFunctionArguments::EnableAnotherEvent

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventApiEventOutput::OutputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::EventApiEventOutput::OutputFunctionArguments::EnableAnotherEvent
- EnableAnotherEvent
- EventApiEventOutputFunctionArguments_EnableAnotherEvent
- EventApiEventOutput::OutputFunctionArguments::EnableAnotherEvent
- targetEventID
- invert
- setOffState

Source pages:
- structwmx3_api_1_1_event_api_event_output_1_1_output_function_arguments_1_1_enable_another_event.html
- structwmx3_api_1_1_event_api_event_output_1_1_output_function_arguments_1_1_enable_another_event.html

Qualified members:
- wmx3Api::EventApiEventOutput::OutputFunctionArguments::EnableAnotherEvent::targetEventID :: unsigned int targetEventID
- wmx3Api::EventApiEventOutput::OutputFunctionArguments::EnableAnotherEvent::invert :: unsigned char invert
- wmx3Api::EventApiEventOutput::OutputFunctionArguments::EnableAnotherEvent::setOffState :: unsigned char setOffState

## Overview

This structure contains arguments for the EnableAnotherEvent output function.

## Data members

Data member: unsigned int targetEventID
Description: The event ID of the event to enable or disable.

Data member: unsigned char invert
Description: If set to 1, the specified event is disabled when this event is triggered. If set to 0, the specified event is enabled.

Data member: unsigned char setOffState
Description: If set to 1, in addition to the operation when the event is triggered, the specified event is disabled (or enabled if invert is 1) when the event is not triggered. If set to 0, no operation is executed when the event is not
triggered.
