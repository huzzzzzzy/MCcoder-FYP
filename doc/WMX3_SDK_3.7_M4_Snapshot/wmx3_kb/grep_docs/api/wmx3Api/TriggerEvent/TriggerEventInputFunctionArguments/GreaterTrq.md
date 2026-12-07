# wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::GreaterTrq

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::GreaterTrq
- GreaterTrq
- TriggerEventInputFunctionArguments_GreaterTrq
- TriggerEvent::TriggerEventInputFunctionArguments::GreaterTrq
- axis
- trq
- invert
- enableUnsigned

Source pages:
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_greater_trq.html
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_greater_trq.html

Qualified members:
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::GreaterTrq::axis :: unsigned int axis
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::GreaterTrq::trq :: double trq
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::GreaterTrq::invert :: unsigned char invert
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::GreaterTrq::enableUnsigned :: unsigned char enableUnsigned

## Overview

This structure contains arguments for the GreaterTrq input function type.

## Data members

Data member: unsigned int axis
Description: The axis to monitor.

Data member: double trq
Description: The torque at which the condition becomes TRUE.

Data member: unsigned char invert
Description: If set to 1, the result of the input function is inverted. The condition will be TRUE when the axis torque is not greater than the specified torque. If set to 0, the input function is processed normally.

Data member: unsigned char enableUnsigned
Description: If set to 1, the trq parameter is specified as an unsigned value. The input function is evaluated using the absolute value of the axis torque. If set to 0, the trq parameter is specified as a signed value. The input function is
evaluated using a negative torque when the torque is applied in the negative direction.
