# wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::GreaterPositionError

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::GreaterPositionError
- GreaterPositionError
- axis
- invert
- posError
- useActualFollowingError

Source pages:
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_greater_position_error.html
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_greater_position_error.html

Qualified members:
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::GreaterPositionError::axis :: unsigned int axis
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::GreaterPositionError::invert :: unsigned char invert
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::GreaterPositionError::posError :: double posError
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::GreaterPositionError::useActualFollowingError :: unsigned char useActualFollowingError

## Overview

This structure contains arguments for the GreaterPositionError input function type.

## Data members

Data member: unsigned int axis
Description: The axis to monitor.

Data member: unsigned char invert
Description: If set to 1, the result of the input function is inverted. The condition will be TRUE when the position error is same or lesser than the specified value. If set to 0, the input function is processed normally.

Data member: double posError
Description: The position error at which the condition becomes TRUE. If useActualFollowingError is 0, it is specified in user units; if 1, it is specified in pulse units.

Data member: unsigned char useActualFollowingError
Description: If set to 0, the difference between the command position ( Pos Cmd ) and feedback position ( Actual Pos ) is monitored. If set to 1, feedback following error ( Actual Following Error ) sent from the servo is monitored.
