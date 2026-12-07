# wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::EqualVelocity

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::EqualVelocity
- EqualVelocity
- TriggerEventInputFunctionArguments_EqualVelocity
- TriggerEvent::TriggerEventInputFunctionArguments::EqualVelocity
- axis
- velocity
- useFeedback
- invert
- enableTolerance
- tolerance
- enableUnsigned

Source pages:
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_equal_velocity.html
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_equal_velocity.html

Qualified members:
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::EqualVelocity::axis :: unsigned int axis
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::EqualVelocity::velocity :: double velocity
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::EqualVelocity::useFeedback :: unsigned char useFeedback
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::EqualVelocity::invert :: unsigned char invert
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::EqualVelocity::enableTolerance :: unsigned char enableTolerance
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::EqualVelocity::tolerance :: double tolerance
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::EqualVelocity::enableUnsigned :: unsigned char enableUnsigned

## Overview

This structure contains arguments for the EqualVelocity input function type.

## Data members

Data member: unsigned int axis
Description: The axis to monitor.

Data member: double velocity
Description: The velocity at which the condition becomes TRUE.

Data member: unsigned char useFeedback
Description: If 0, the command velocity will be monitored. If 1, the feedback velocity will be monitored.

Data member: unsigned char invert
Description: If set to 1, the result of the input function is inverted. The condition will be TRUE when the axis is not at the specified velocity. If set to 0, the input function is processed normally.

Data member: unsigned char enableTolerance
Description: If set to 1, the tolerance parameter determines the difference between the specified velocity and the velocity of the axis below which the condition will evaluate to TRUE. If set to 0, the tolerance will be set to the default
value of 0.5 user units per second.

Data member: double tolerance
Description: If the enableTolerance parameter is set to 1, this parameter determines the difference between the specified velocity and the velocity of the axis below which the condition will evaluate to TRUE. This parameter is specified in
units of user units per second.

Data member: unsigned char enableUnsigned
Description: If set to 1, the velocity parameter is specified as an unsigned value. The input function is evaluated using the absolute value of the axis velocity. If set to 0, the velocity parameter is specified as a signed value. The input
function is evaluated using a negative velocity when traveling in the negative direction.
