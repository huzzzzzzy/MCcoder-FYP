# wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::MBit

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::MBit
- MBit
- TriggerEventInputFunctionArguments_MBit
- TriggerEvent::TriggerEventInputFunctionArguments::MBit
- byteAddress
- bitAddress
- invert

Source pages:
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_m_bit.html
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_m_bit.html

Qualified members:
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::MBit::byteAddress :: unsigned int byteAddress
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::MBit::bitAddress :: unsigned char bitAddress
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::MBit::invert :: unsigned char invert

## Overview

This structure contains arguments for the MBit input function type.

## Data members

Data member: unsigned int byteAddress
Description: The byte address of the user memory bit.

Data member: unsigned char bitAddress
Description: The bit address of the user memory bit.

Data member: unsigned char invert
Description: If set to 1, the value of the user memory bit will be inverted when evaluating the condition. In this case, the condition will be TRUE when the user memory bit is 0. If set to 0, the user memory bit is processed normally.
