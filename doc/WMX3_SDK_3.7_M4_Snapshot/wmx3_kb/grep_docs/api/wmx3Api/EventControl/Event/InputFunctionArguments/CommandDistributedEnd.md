# wmx3Api::EventControl::Event::InputFunctionArguments::CommandDistributedEnd

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventControl::Event::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::Event::InputFunctionArguments::CommandDistributedEnd
- CommandDistributedEnd
- EventControl_Event_InputFunctionArguments_CommandDistributedEnd
- EventControl::Event::InputFunctionArguments::CommandDistributedEnd
- axis
- invert

Source pages:
- structwmx3_api_1_1_event_control_1_1_event_1_1_input_function_arguments_1_1_command_distributed_end.html
- structwmx3_api_1_1_event_control_1_1_event_1_1_input_function_arguments_1_1_command_distributed_end.html

Qualified members:
- wmx3Api::EventControl::Event::InputFunctionArguments::CommandDistributedEnd::axis :: unsigned int axis
- wmx3Api::EventControl::Event::InputFunctionArguments::CommandDistributedEnd::invert :: unsigned char invert

## Overview

This structure contains arguments for the CommandDistributedEnd input function type.

## Data members

Data member: unsigned int axis
Description: The axis to monitor.

Data member: unsigned char invert
Description: If set to 1, the logic of the input function is inverted. The event will trigger when the axis command distribution end signal is 0. If set to 0, the input function is processed normally.
