# wmx3Api::CoreMotionEventInput::InputFunctionArguments::CommandDistributedEnd

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::CoreMotionEventInput::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::CommandDistributedEnd
- CommandDistributedEnd
- CoreMotionEventInputFunctionArguments_CommandDistributedEnd
- CoreMotionEventInput::InputFunctionArguments::CommandDistributedEnd
- axis
- invert

Source pages:
- structwmx3_api_1_1_core_motion_event_input_1_1_input_function_arguments_1_1_command_distributed_end.html
- structwmx3_api_1_1_core_motion_event_input_1_1_input_function_arguments_1_1_command_distributed_end.html

Qualified members:
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::CommandDistributedEnd::axis :: unsigned int axis
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::CommandDistributedEnd::invert :: unsigned char invert

## Overview

This structure contains arguments for the CommandDistributedEnd input function.

## Data members

Data member: unsigned int axis
Description: The axis to monitor.

Data member: unsigned char invert
Description: If set to 1, the condition for the event to trigger is inverted. If set to 0, the event triggers normally.
