# wmx3Api::CoreMotionEventInput::InputFunctionArguments::GreaterPos

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::CoreMotionEventInput::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::GreaterPos
- GreaterPos
- CoreMotionEventInputFunctionArguments_GreaterPos
- CoreMotionEventInput::InputFunctionArguments::GreaterPos
- axis
- pos
- disablePositiveDirection
- disableNegativeDirection
- useFeedback
- invert

Source pages:
- structwmx3_api_1_1_core_motion_event_input_1_1_input_function_arguments_1_1_greater_pos.html
- structwmx3_api_1_1_core_motion_event_input_1_1_input_function_arguments_1_1_greater_pos.html

Qualified members:
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::GreaterPos::axis :: unsigned int axis
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::GreaterPos::pos :: double pos
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::GreaterPos::disablePositiveDirection :: unsigned char disablePositiveDirection
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::GreaterPos::disableNegativeDirection :: unsigned char disableNegativeDirection
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::GreaterPos::useFeedback :: unsigned char useFeedback
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::GreaterPos::invert :: unsigned char invert

## Overview

This structure contains arguments for the GreaterPos input function.

## Data members

Data member: unsigned int axis
Description: The axis to monitor.

Data member: double pos
Description: The position at which the event is triggered.

Data member: unsigned char disablePositiveDirection
Description: If 0, process the input function normally. If 1, the event will not trigger while the axis is stationary or traveling in the positive direction.

Data member: unsigned char disableNegativeDirection
Description: If 0, process the input function normally. If 1, the event will not trigger while the axis is stationary or traveling in the negative direction.

Data member: unsigned char useFeedback
Description: If 0, the command position will be monitored. If 1, the feedback position will be monitored.

Data member: unsigned char invert
Description: If set to 1, the condition for the event to trigger is inverted. If set to 0, the event triggers normally.
