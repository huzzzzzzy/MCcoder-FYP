# wmx3Api::CoreMotionEventInput::InputFunctionArguments::InPos

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::CoreMotionEventInput::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::InPos
- InPos
- CoreMotionEventInputFunctionArguments_InPos
- CoreMotionEventInput::InputFunctionArguments::InPos
- axis
- invert
- channel

Source pages:
- structwmx3_api_1_1_core_motion_event_input_1_1_input_function_arguments_1_1_in_pos.html
- structwmx3_api_1_1_core_motion_event_input_1_1_input_function_arguments_1_1_in_pos.html

Qualified members:
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::InPos::axis :: unsigned int axis
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::InPos::invert :: unsigned char invert
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::InPos::channel :: unsigned int channel

## Overview

This structure contains arguments for the InPos input function.

## Data members

Data member: unsigned int axis
Description: The axis to monitor.

Data member: unsigned char invert
Description: If set to 1, the condition for the event to trigger is inverted. If set to 0, the event triggers normally.

Data member: unsigned int channel
Description: The channel of the In Position signal.
