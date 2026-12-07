# wmx3Api::CoreMotionEventInput::InputFunctionArguments::GreaterPositionError

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::CoreMotionEventInput::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::GreaterPositionError
- GreaterPositionError
- axis
- invert
- posError
- useActualFollowingError

Source pages:
- structwmx3_api_1_1_core_motion_event_input_1_1_input_function_arguments_1_1_greater_position_error.html
- structwmx3_api_1_1_core_motion_event_input_1_1_input_function_arguments_1_1_greater_position_error.html

Qualified members:
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::GreaterPositionError::axis :: unsigned int axis
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::GreaterPositionError::invert :: unsigned char invert
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::GreaterPositionError::posError :: double posError
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::GreaterPositionError::useActualFollowingError :: unsigned char useActualFollowingError

## Overview

This structure contains arguments for the GreaterPositionError input function.

## Data members

Data member: unsigned int axis
Description: The axis to monitor.

Data member: unsigned char invert
Description: If set to 1, the condition for the event to trigger is inverted. If set to 0, the event triggers normally.

Data member: double posError
Description: The position error at which the event is triggered. If useActualFollowingError is 0, it is specified in user units; if 1, it is specified in pulse units.

Data member: unsigned char useActualFollowingError
Description: If set to 0, the difference between the command position ( Pos Cmd ) and feedback position ( Actual Pos ) is monitored. If set to 1, feedback following error ( Actual Following Error ) sent from the servo is monitored.
