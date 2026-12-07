# wmx3Api::EventApiEventInput::InputFunctionArguments::AnotherEvent

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventApiEventInput::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::EventApiEventInput::InputFunctionArguments::AnotherEvent
- AnotherEvent
- EventApiEventInputFunctionArguments_AnotherEvent
- EventApiEventInput::InputFunctionArguments::AnotherEvent
- eventID
- invert

Source pages:
- structwmx3_api_1_1_event_api_event_input_1_1_input_function_arguments_1_1_another_event.html
- structwmx3_api_1_1_event_api_event_input_1_1_input_function_arguments_1_1_another_event.html

Qualified members:
- wmx3Api::EventApiEventInput::InputFunctionArguments::AnotherEvent::eventID :: unsigned int eventID
- wmx3Api::EventApiEventInput::InputFunctionArguments::AnotherEvent::invert :: unsigned char invert

## Overview

This structure contains arguments for the AnotherEvent input function.

## Data members

Data member: unsigned int eventID
Description: The event ID of the other event.

Data member: unsigned char invert
Description: If set to 1, this event will trigger when the condition for the other event is not satisfied. If set to 0, this event triggers normally.
