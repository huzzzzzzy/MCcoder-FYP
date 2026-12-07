# wmx3Api::EventControl::Event::InputFunctionArguments::RemainingTime

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventControl::Event::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::Event::InputFunctionArguments::RemainingTime
- RemainingTime
- EventControl_Event_InputFunctionArguments_RemainingTime
- EventControl::Event::InputFunctionArguments::RemainingTime
- axis
- invert
- timeMilliseconds
- disableIdleAxisTrigger

Source pages:
- structwmx3_api_1_1_event_control_1_1_event_1_1_input_function_arguments_1_1_remaining_time.html
- structwmx3_api_1_1_event_control_1_1_event_1_1_input_function_arguments_1_1_remaining_time.html

Qualified members:
- wmx3Api::EventControl::Event::InputFunctionArguments::RemainingTime::axis :: unsigned int axis
- wmx3Api::EventControl::Event::InputFunctionArguments::RemainingTime::invert :: unsigned char invert
- wmx3Api::EventControl::Event::InputFunctionArguments::RemainingTime::timeMilliseconds :: double timeMilliseconds
- wmx3Api::EventControl::Event::InputFunctionArguments::RemainingTime::disableIdleAxisTrigger :: unsigned char disableIdleAxisTrigger

## Overview

This structure contains arguments for the RemainingTime input function type.

## Data members

Data member: unsigned int axis
Description: The axis to monitor.

Data member: unsigned char invert
Description: If set to 1, the logic of the input function is inverted. The event will trigger when the axis remaining time for the position command is greater than the specified value. The event will not trigger if the axis is not executing
a position command. If set to 0, the input function is processed normally.

Data member: double timeMilliseconds
Description: The time at which the event output will trigger, in units of milliseconds.

Data member: unsigned char disableIdleAxisTrigger
Description: If set to 1, the event will not trigger while the axis is in the Idle operation state. If set to 0, the event will trigger when the axis is in the Idle operation state.
