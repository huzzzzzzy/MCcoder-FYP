# wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::GreaterVelocity

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::GreaterVelocity
- GreaterVelocity
- TriggerEventInputFunctionArguments_GreaterVelocity
- TriggerEvent::TriggerEventInputFunctionArguments::GreaterVelocity
- axis
- velocity
- useFeedback
- invert
- enableUnsigned

Source pages:
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_greater_velocity.html
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_greater_velocity.html

Qualified members:
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::GreaterVelocity::axis :: unsigned int axis
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::GreaterVelocity::velocity :: double velocity
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::GreaterVelocity::useFeedback :: unsigned char useFeedback
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::GreaterVelocity::invert :: unsigned char invert
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::GreaterVelocity::enableUnsigned :: unsigned char enableUnsigned

## Overview

This structure contains arguments for the GreaterVelocity input function type.

## Data members

Data member: unsigned int axis
Description: The axis to monitor.

Data member: double velocity
Description: The velocity at which the condition becomes TRUE.

Data member: unsigned char useFeedback
Description: If 0, the command velocity will be monitored. If 1, the feedback velocity will be monitored.

Data member: unsigned char invert
Description: If set to 1, the result of the input function is inverted. The condition will be TRUE when the axis velocity is not greater than the specified velocity. If set to 0, the input function is processed normally.

Data member: unsigned char enableUnsigned
Description: If set to 1, the velocity parameter is specified as an unsigned value. The input function is evaluated using the absolute value of the axis velocity. If set to 0, the velocity parameter is specified as a signed value. The input
function is evaluated using a negative velocity when traveling in the negative direction.
