# wmx3Api::CoreMotionEventInput::InputFunctionArguments::EqualPos

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::CoreMotionEventInput::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::EqualPos
- EqualPos
- CoreMotionEventInputFunctionArguments_EqualPos
- CoreMotionEventInput::InputFunctionArguments::EqualPos
- axis
- pos
- disablePositiveDirection
- disableNegativeDirection
- useFeedback
- invert
- enableTolerance
- tolerance

Source pages:
- structwmx3_api_1_1_core_motion_event_input_1_1_input_function_arguments_1_1_equal_pos.html
- structwmx3_api_1_1_core_motion_event_input_1_1_input_function_arguments_1_1_equal_pos.html

Qualified members:
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::EqualPos::axis :: unsigned int axis
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::EqualPos::pos :: double pos
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::EqualPos::disablePositiveDirection :: unsigned char disablePositiveDirection
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::EqualPos::disableNegativeDirection :: unsigned char disableNegativeDirection
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::EqualPos::useFeedback :: unsigned char useFeedback
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::EqualPos::invert :: unsigned char invert
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::EqualPos::enableTolerance :: unsigned char enableTolerance
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::EqualPos::tolerance :: double tolerance

## Overview

This structure contains arguments for the EqualPos input function.

## Data members

Data member: unsigned int axis
Description: The axis to monitor.

Data member: double pos
Description: The position at which the event is triggered.

Data member: unsigned char disablePositiveDirection
Description: If 0, process the input function normally. If 1, the event will not trigger when the specified axis passes through the specified position while traveling in the positive direction.

Data member: unsigned char disableNegativeDirection
Description: If 0, process the input function normally. If 1, the event will not trigger when the specified axis passes through the specified position while traveling in the negative direction.

Data member: unsigned char useFeedback
Description: If 0, the command position will be monitored. If 1, the feedback position will be monitored.

Data member: unsigned char invert
Description: If set to 1, the condition for the event to trigger is inverted. If set to 0, the event triggers normally.

Data member: unsigned char enableTolerance
Description: If set to 1, the tolerance parameter determines the difference between the specified position and the position of the axis below which the event is triggered. If set to 0, the tolerance will be set to the default value of 0.5
user units.

Data member: double tolerance
Description: If the enableTolerance parameter is set to 1, this parameter determines the difference between the specified position and the position of the axis below which the event is triggered. This parameter is specified in units of user
units.
