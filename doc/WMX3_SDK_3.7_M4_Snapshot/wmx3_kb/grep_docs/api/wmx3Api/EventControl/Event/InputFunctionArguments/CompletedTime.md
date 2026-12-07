# wmx3Api::EventControl::Event::InputFunctionArguments::CompletedTime

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventControl::Event::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::Event::InputFunctionArguments::CompletedTime
- CompletedTime
- EventControl_Event_InputFunctionArguments_CompletedTime
- EventControl::Event::InputFunctionArguments::CompletedTime
- axis
- invert
- timeMilliseconds
- disableIdleAxisTrigger

Source pages:
- structwmx3_api_1_1_event_control_1_1_event_1_1_input_function_arguments_1_1_completed_time.html
- structwmx3_api_1_1_event_control_1_1_event_1_1_input_function_arguments_1_1_completed_time.html

Qualified members:
- wmx3Api::EventControl::Event::InputFunctionArguments::CompletedTime::axis :: unsigned int axis
- wmx3Api::EventControl::Event::InputFunctionArguments::CompletedTime::invert :: unsigned char invert
- wmx3Api::EventControl::Event::InputFunctionArguments::CompletedTime::timeMilliseconds :: double timeMilliseconds
- wmx3Api::EventControl::Event::InputFunctionArguments::CompletedTime::disableIdleAxisTrigger :: unsigned char disableIdleAxisTrigger

## Overview

This structure contains arguments for the CompletedTime input function type.

## Data members

Data member: unsigned int axis
Description: The axis to monitor.

Data member: unsigned char invert
Description: If set to 1, the logic of the input function is inverted. The event will trigger when the axis elapsed time for the position command is less than the specified value. The event will not trigger if the axis is not executing a
position command. If set to 0, the input function is processed normally.

Data member: double timeMilliseconds
Description: The time at which the event output will trigger, in units of milliseconds.

Data member: unsigned char disableIdleAxisTrigger
Description: If set to 1, the event will not trigger while the axis is in the Idle operation state. If set to 0, the event will trigger when the axis is in the Idle operation state.
