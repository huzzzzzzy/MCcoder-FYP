# wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::NotReg

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::NotReg
- NotReg
- TriggerEventInputFunctionArguments_NotReg
- TriggerEvent::TriggerEventInputFunctionArguments::NotReg
- regNumber
- invert

Source pages:
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_not_reg.html
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_not_reg.html

Qualified members:
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::NotReg::regNumber :: unsigned int regNumber
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::NotReg::invert :: unsigned char invert

## Overview

This structure contains arguments for the NotReg input function type.

## Data members

Data member: unsigned int regNumber
Description: The number of the register. This must be between 0 and 7.

Data member: unsigned char invert
Description: If set to 1, the value of the register will be inverted when evaluating the condition. In this case, the condition will be TRUE when the register is 1. If set to 0, the register is processed normally.
