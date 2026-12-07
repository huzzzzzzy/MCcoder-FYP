# wmx3Api::CoreMotionEventInput::InputFunctionArguments::LessTrq

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::CoreMotionEventInput::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::LessTrq
- LessTrq
- CoreMotionEventInputFunctionArguments_LessTrq
- CoreMotionEventInput::InputFunctionArguments::LessTrq
- axis
- trq
- invert
- enableUnsigned

Source pages:
- structwmx3_api_1_1_core_motion_event_input_1_1_input_function_arguments_1_1_less_trq.html
- structwmx3_api_1_1_core_motion_event_input_1_1_input_function_arguments_1_1_less_trq.html

Qualified members:
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::LessTrq::axis :: unsigned int axis
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::LessTrq::trq :: double trq
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::LessTrq::invert :: unsigned char invert
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::LessTrq::enableUnsigned :: unsigned char enableUnsigned

## Overview

This structure contains arguments for the LessTrq input function.

## Data members

Data member: unsigned int axis
Description: The axis to monitor.

Data member: double trq
Description: The torque at which the event is triggered.

Data member: unsigned char invert
Description: If set to 1, the condition for the event to trigger is inverted. If set to 0, the event triggers normally.

Data member: unsigned char enableUnsigned
Description: If set to 1, the trq parameter is specified as an unsigned value. The condition is evaluated using the absolute value of the axis torque. If set to 0, the trq parameter is specified as a signed value. The condition is evaluated
using the axis torque that is negative when applied in the negative direction.
