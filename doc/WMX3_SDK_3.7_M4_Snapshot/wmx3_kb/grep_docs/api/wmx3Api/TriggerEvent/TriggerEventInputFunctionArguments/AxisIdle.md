# wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::AxisIdle

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::AxisIdle
- AxisIdle
- axis
- invert

Source pages:
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_axis_idle.html
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_axis_idle.html

Qualified members:
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::AxisIdle::axis :: unsigned int axis
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::AxisIdle::invert :: unsigned char invert

## Overview

This structure contains arguments for the AxisIdle input function type.

## Data members

Data member: unsigned int axis
Description: The axis to monitor.

Data member: unsigned char invert
Description: If set to 1, the result of the input function is inverted. The condition will be TRUE when the axis is not in the Idle operation state. If set to 0, the input function is processed normally.
