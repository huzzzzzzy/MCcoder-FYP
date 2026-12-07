# wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::NandReg

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::NandReg
- NandReg
- TriggerEventInputFunctionArguments_NandReg
- TriggerEvent::TriggerEventInputFunctionArguments::NandReg
- regNumber
- invert

Source pages:
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_nand_reg.html
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_nand_reg.html

## Overview

This structure contains arguments for the NandReg input function type.

## Data members

Data member: unsigned int regNumber [2]
Description: The number of the first register is specified in regNumber[0]. The number of the second register is specified in regNumber[1].

Data member: unsigned char invert [2]
Description: If invert[0] is set to 1, the value of the first register will be inverted when evaluating the condition. If invert[0] is set to 0, the first register is processed normally. If invert[1] is set to 1, the value of the second
register will be inverted when evaluating the condition. If invert[1] is set to 0, the second register is processed normally.
