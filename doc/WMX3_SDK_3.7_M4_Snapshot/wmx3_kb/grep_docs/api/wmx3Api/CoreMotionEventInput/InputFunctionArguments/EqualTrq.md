# wmx3Api::CoreMotionEventInput::InputFunctionArguments::EqualTrq

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::CoreMotionEventInput::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::EqualTrq
- EqualTrq
- CoreMotionEventInputFunctionArguments_EqualTrq
- CoreMotionEventInput::InputFunctionArguments::EqualTrq
- axis
- trq
- invert
- enableTolerance
- tolerance
- enableUnsigned

Source pages:
- structwmx3_api_1_1_core_motion_event_input_1_1_input_function_arguments_1_1_equal_trq.html
- structwmx3_api_1_1_core_motion_event_input_1_1_input_function_arguments_1_1_equal_trq.html

Qualified members:
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::EqualTrq::axis :: unsigned int axis
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::EqualTrq::trq :: double trq
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::EqualTrq::invert :: unsigned char invert
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::EqualTrq::enableTolerance :: unsigned char enableTolerance
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::EqualTrq::tolerance :: double tolerance
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::EqualTrq::enableUnsigned :: unsigned char enableUnsigned

## Overview

This structure contains arguments for the EqualTrq input function.

## Data members

Data member: unsigned int axis
Description: The axis to monitor.

Data member: double trq
Description: The torque at which the event is triggered.

Data member: unsigned char invert
Description: If set to 1, the condition for the event to trigger is inverted. If set to 0, the event triggers normally.

Data member: unsigned char enableTolerance
Description: If set to 1, the tolerance parameter determines the difference between the specified torque and the torque of the axis below which the event is triggered. If set to 0, the tolerance will be set to the default value of 0.5 (in
0.1% units, indicating a tolerance of 0.05%).

Data member: double tolerance
Description: If the enableTolerance parameter is set to 1, this parameter determines the difference between the specified torque and the torque of the axis below which the event is triggered. This parameter is specified in 0.1% units.

Data member: unsigned char enableUnsigned
Description: If set to 1, the trq parameter is specified as an unsigned value. The condition is evaluated using the absolute value of the axis torque. If set to 0, the trq parameter is specified as a signed value. The condition is evaluated
using the axis torque that is negative when applied in the negative direction.
