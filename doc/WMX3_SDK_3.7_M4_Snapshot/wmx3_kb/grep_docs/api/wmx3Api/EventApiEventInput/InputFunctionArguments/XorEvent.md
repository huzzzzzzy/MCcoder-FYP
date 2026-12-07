# wmx3Api::EventApiEventInput::InputFunctionArguments::XorEvent

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventApiEventInput::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::EventApiEventInput::InputFunctionArguments::XorEvent
- XorEvent
- EventApiEventInputFunctionArguments_XorEvent
- EventApiEventInput::InputFunctionArguments::XorEvent
- eventID
- invert
- invertResult

Source pages:
- structwmx3_api_1_1_event_api_event_input_1_1_input_function_arguments_1_1_xor_event.html
- structwmx3_api_1_1_event_api_event_input_1_1_input_function_arguments_1_1_xor_event.html

Qualified members:
- wmx3Api::EventApiEventInput::InputFunctionArguments::XorEvent::invertResult :: unsigned char invertResult

## Overview

This structure contains arguments for the XorEvent input function.

## Data members

Data member: unsigned int eventID [2]
Description: The event ID of the two other events.

Data member: unsigned char invert [2]
Description: If set to 1, the triggered state for the other event of that index is inverted. If set to 0, the triggered state is processed normally.

Data member: unsigned char invertResult
Description: If set to 1, the condition for this event to trigger is inverted. If set to 0, this event triggers normally.
