# wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::EqualTrq

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::EqualTrq
- EqualTrq
- TriggerEventInputFunctionArguments_EqualTrq
- TriggerEvent::TriggerEventInputFunctionArguments::EqualTrq
- axis
- trq
- invert
- enableTolerance
- tolerance
- enableUnsigned

Source pages:
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_equal_trq.html
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_equal_trq.html

Qualified members:
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::EqualTrq::axis :: unsigned int axis
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::EqualTrq::trq :: double trq
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::EqualTrq::invert :: unsigned char invert
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::EqualTrq::enableTolerance :: unsigned char enableTolerance
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::EqualTrq::tolerance :: double tolerance
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::EqualTrq::enableUnsigned :: unsigned char enableUnsigned

## Overview

This structure contains arguments for the EqualTrq input function type.

## Data members

Data member: unsigned int axis
Description: The axis to monitor.

Data member: double trq
Description: The torque at which the condition becomes TRUE.

Data member: unsigned char invert
Description: If set to 1, the result of the input function is inverted. The condition will be TRUE when the axis is not at the specified torque. If set to 0, the input function is processed normally.

Data member: unsigned char enableTolerance
Description: If set to 1, the tolerance parameter determines the difference between the specified torque and the torque of the axis below which the condition will evaluate to TRUE. If set to 0, the tolerance will be set to the default value
of 0.5 (in 0.1% units, indicating a tolerance of 0.05%).

Data member: double tolerance
Description: If the enableTolerance parameter is set to 1, this parameter determines the difference between the specified torque and the torque of the axis below which the condition will evaluate to TRUE. This parameter is specified in 0.1%
units.

Data member: unsigned char enableUnsigned
Description: If set to 1, the trq parameter is specified as an unsigned value. The input function is evaluated using the absolute value of the axis torque. If set to 0, the trq parameter is specified as a signed value. The input function is
evaluated using a negative torque when the torque is applied in the negative direction.
