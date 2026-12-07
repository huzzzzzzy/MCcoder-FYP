# wmx3Api::EventControl::Event::InputFunctionArguments::LessVelocity

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventControl::Event::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::Event::InputFunctionArguments::LessVelocity
- LessVelocity
- EventControl_Event_InputFunctionArguments_LessVelocity
- EventControl::Event::InputFunctionArguments::LessVelocity
- axis
- velocity
- useFeedback
- invert
- enableUnsigned

Source pages:
- structwmx3_api_1_1_event_control_1_1_event_1_1_input_function_arguments_1_1_less_velocity.html
- structwmx3_api_1_1_event_control_1_1_event_1_1_input_function_arguments_1_1_less_velocity.html

Qualified members:
- wmx3Api::EventControl::Event::InputFunctionArguments::LessVelocity::axis :: unsigned int axis
- wmx3Api::EventControl::Event::InputFunctionArguments::LessVelocity::velocity :: double velocity
- wmx3Api::EventControl::Event::InputFunctionArguments::LessVelocity::useFeedback :: unsigned char useFeedback
- wmx3Api::EventControl::Event::InputFunctionArguments::LessVelocity::invert :: unsigned char invert
- wmx3Api::EventControl::Event::InputFunctionArguments::LessVelocity::enableUnsigned :: unsigned char enableUnsigned

## Overview

This structure contains arguments for the LessVelocity input function type.

## Data members

Data member: unsigned int axis
Description: The axis to monitor.

Data member: double velocity
Description: The velocity at which the event output will trigger.

Data member: unsigned char useFeedback
Description: If 0, the command velocity will be monitored. If 1, the feedback velocity will be monitored.

Data member: unsigned char invert
Description: If set to 1, the logic of the input function is inverted. The event will trigger when the axis velocity is not less than the specified velocity. If set to 0, the input function is processed normally.

Data member: unsigned char enableUnsigned
Description: If set to 1, the velocity parameter is specified as an unsigned value. The input function is evaluated using the absolute value of the axis velocity. If set to 0, the velocity parameter is specified as a signed value. The input
function is evaluated using the axis velocity that is negative when traveling in the negative direction.
