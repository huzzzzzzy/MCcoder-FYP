# wmx3Api::EventApiEventInput::InputFunctionArguments::DelayAnotherEvent

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventApiEventInput::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::EventApiEventInput::InputFunctionArguments::DelayAnotherEvent
- DelayAnotherEvent
- EventApiEventInputFunctionArguments_DelayAnotherEvent
- EventApiEventInput::InputFunctionArguments::DelayAnotherEvent
- eventID
- invert
- delayTime

Source pages:
- structwmx3_api_1_1_event_api_event_input_1_1_input_function_arguments_1_1_delay_another_event.html
- structwmx3_api_1_1_event_api_event_input_1_1_input_function_arguments_1_1_delay_another_event.html

Qualified members:
- wmx3Api::EventApiEventInput::InputFunctionArguments::DelayAnotherEvent::eventID :: unsigned int eventID
- wmx3Api::EventApiEventInput::InputFunctionArguments::DelayAnotherEvent::invert :: unsigned char invert
- wmx3Api::EventApiEventInput::InputFunctionArguments::DelayAnotherEvent::delayTime :: unsigned int delayTime

## Overview

This structure contains arguments for the DelayAnotherEvent input function.

## Data members

Data member: unsigned int eventID
Description: The event ID of the other event.

Data member: unsigned char invert
Description: If set to 1, this event will trigger when the condition for the other event is not satisfied for the specified time. If set to 0, this event triggers normally.

Data member: unsigned int delayTime
Description: The time that the other event remains triggered until this event is triggered, in milliseconds.
