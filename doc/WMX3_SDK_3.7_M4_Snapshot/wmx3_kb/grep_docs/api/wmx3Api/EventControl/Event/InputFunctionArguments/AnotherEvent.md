# wmx3Api::EventControl::Event::InputFunctionArguments::AnotherEvent

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventControl::Event::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::Event::InputFunctionArguments::AnotherEvent
- AnotherEvent
- EventControl_Event_InputFunctionArguments_AnotherEvent
- EventControl::Event::InputFunctionArguments::AnotherEvent
- eventID
- invert

Source pages:
- structwmx3_api_1_1_event_control_1_1_event_1_1_input_function_arguments_1_1_another_event.html
- structwmx3_api_1_1_event_control_1_1_event_1_1_input_function_arguments_1_1_another_event.html

Qualified members:
- wmx3Api::EventControl::Event::InputFunctionArguments::AnotherEvent::eventID :: unsigned int eventID
- wmx3Api::EventControl::Event::InputFunctionArguments::AnotherEvent::invert :: unsigned char invert

## Overview

This structure contains arguments for the AnotherEvent input function type.

## Data members

Data member: unsigned int eventID
Description: The id number of the other event.

Data member: unsigned char invert
Description: If set to 1, the result of the input function of the other event is inverted. This event will trigger when the other event would not trigger, and this event will not trigger when the other event would trigger. If set to 0, the
result of the input function of the other event is processed normally.
