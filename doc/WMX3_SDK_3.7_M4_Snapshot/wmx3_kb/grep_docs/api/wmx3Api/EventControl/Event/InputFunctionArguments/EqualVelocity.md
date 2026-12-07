# wmx3Api::EventControl::Event::InputFunctionArguments::EqualVelocity

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventControl::Event::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::Event::InputFunctionArguments::EqualVelocity
- EqualVelocity
- EventControl_Event_InputFunctionArguments_EqualVelocity
- EventControl::Event::InputFunctionArguments::EqualVelocity
- axis
- velocity
- useFeedback
- invert
- enableTolerance
- tolerance
- enableUnsigned

Source pages:
- structwmx3_api_1_1_event_control_1_1_event_1_1_input_function_arguments_1_1_equal_velocity.html
- structwmx3_api_1_1_event_control_1_1_event_1_1_input_function_arguments_1_1_equal_velocity.html

Qualified members:
- wmx3Api::EventControl::Event::InputFunctionArguments::EqualVelocity::axis :: unsigned int axis
- wmx3Api::EventControl::Event::InputFunctionArguments::EqualVelocity::velocity :: double velocity
- wmx3Api::EventControl::Event::InputFunctionArguments::EqualVelocity::useFeedback :: unsigned char useFeedback
- wmx3Api::EventControl::Event::InputFunctionArguments::EqualVelocity::invert :: unsigned char invert
- wmx3Api::EventControl::Event::InputFunctionArguments::EqualVelocity::enableTolerance :: unsigned char enableTolerance
- wmx3Api::EventControl::Event::InputFunctionArguments::EqualVelocity::tolerance :: double tolerance
- wmx3Api::EventControl::Event::InputFunctionArguments::EqualVelocity::enableUnsigned :: unsigned char enableUnsigned

## Overview

This structure contains arguments for the EqualVelocity input function type.

## Data members

Data member: unsigned int axis
Description: The axis to monitor.

Data member: double velocity
Description: The velocity at which the event output will trigger.

Data member: unsigned char useFeedback
Description: If 0, the command velocity will be monitored. If 1, the feedback velocity will be monitored.

Data member: unsigned char invert
Description: If set to 1, the logic of the input function is inverted. The event will trigger when the axis is not at the specified velocity. If set to 0, the input function is processed normally.

Data member: unsigned char enableTolerance
Description: If set to 1, the tolerance parameter determines the difference between the specified velocity and the velocity of the axis below which the event output will trigger. If set to 0, the tolerance will be set to the default value
of 0.5 user units per second.

Data member: double tolerance
Description: If the enableTolerance parameter is set to 1, this parameter determines the difference between the specified velocity and the velocity of the axis below which the event output will trigger. This parameter is specified in units
of user units per second.

Data member: unsigned char enableUnsigned
Description: If set to 1, the velocity parameter is specified as an unsigned value. The input function is evaluated using the absolute value of the axis velocity. If set to 0, the velocity parameter is specified as a signed value. The input
function is evaluated using the axis velocity that is negative when traveling in the negative direction.
