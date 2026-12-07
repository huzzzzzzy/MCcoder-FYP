# wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::NandMBit

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::NandMBit
- NandMBit
- TriggerEventInputFunctionArguments_NandMBit
- TriggerEvent::TriggerEventInputFunctionArguments::NandMBit
- byteAddress
- bitAddress
- invert

Source pages:
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_nand_m_bit.html
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_nand_m_bit.html

## Overview

This structure contains arguments for the NandMBit input function type.

## Data members

Data member: unsigned int byteAddress [2]
Description: The byte address of the first user memory bit is specified in byteAddress[0]. The byte address of the second user memory bit is specified in byteAddress[1].

Data member: unsigned char bitAddress [2]
Description: The bit address of the first user memory bit is specified in bitAddress[0]. The bit address of the second user memory bit is specified in bitAddress[1].

Data member: unsigned char invert [2]
Description: If invert[0] is set to 1, the value of the first user memory bit will be inverted when evaluating the condition. If invert[0] is set to 0, the first user memory bit is processed normally. If invert[1] is set to 1, the value of
the second user memory bit will be inverted when evaluating the condition. If invert[1] is set to 0, the second user memory bit is processed normally.
