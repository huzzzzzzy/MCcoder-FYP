# wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::Reg

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: type
Owner: wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments

Aliases:
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::Reg
- Reg
- TriggerEventInputFunctionArguments_Reg
- TriggerEvent::TriggerEventInputFunctionArguments::Reg
- regNumber
- invert

Source pages:
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_reg.html
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_reg.html

Qualified members:
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::Reg::regNumber :: unsigned int regNumber
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::Reg::invert :: unsigned char invert

## Overview

This structure contains arguments for the Reg input function type.

## Data members

Data member: unsigned int regNumber
Description: The number of the register. This must be between 0 and 7.

Data member: unsigned char invert
Description: If set to 1, the value of the register will be inverted when evaluating the condition. In this case, the condition will be TRUE when the register is 0. If set to 0, the register is processed normally.
