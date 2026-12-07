# wmx3Api::CoreMotionEventInput::InputFunctionArguments::AxisCmdMode

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::CoreMotionEventInput::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::AxisCmdMode
- AxisCmdMode
- axis
- axisCommandMode
- useFeedback
- invert

Source pages:
- structwmx3_api_1_1_core_motion_event_input_1_1_input_function_arguments_1_1_axis_cmd_mode.html
- structwmx3_api_1_1_core_motion_event_input_1_1_input_function_arguments_1_1_axis_cmd_mode.html

Qualified members:
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::AxisCmdMode::axis :: unsigned int axis
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::AxisCmdMode::axisCommandMode :: AxisCommandMode::T axisCommandMode
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::AxisCmdMode::useFeedback :: unsigned char useFeedback
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::AxisCmdMode::invert :: unsigned char invert

## Overview

This structure contains arguments for the AxisCmdMode input function.

## Data members

Data member: unsigned int axis
Description: The axis to monitor.

Data member: AxisCommandMode::T axisCommandMode
Description: The axis command mode at which the event is triggered.

Data member: unsigned char useFeedback
Description: If 0, the value of the Axis Command Mode status will be monitored. If 1, the value of the Axis Command Mode Feedback status will be monitored.

Data member: unsigned char invert
Description: If set to 1, the condition for the event to trigger is inverted. If set to 0, the event triggers normally.
