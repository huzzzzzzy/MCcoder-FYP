# wmx3Api::UserMemoryEventInput::InputFunctionArguments::NotMBit

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::UserMemoryEventInput::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemoryEventInput::InputFunctionArguments::NotMBit
- NotMBit
- UserMemoryEventInputFunctionArguments_NotMBit
- UserMemoryEventInput::InputFunctionArguments::NotMBit
- byteAddress
- bitAddress
- invert

Source pages:
- structwmx3_api_1_1_user_memory_event_input_1_1_input_function_arguments_1_1_not_m_bit.html
- structwmx3_api_1_1_user_memory_event_input_1_1_input_function_arguments_1_1_not_m_bit.html

Qualified members:
- wmx3Api::UserMemoryEventInput::InputFunctionArguments::NotMBit::byteAddress :: unsigned int byteAddress
- wmx3Api::UserMemoryEventInput::InputFunctionArguments::NotMBit::bitAddress :: unsigned char bitAddress
- wmx3Api::UserMemoryEventInput::InputFunctionArguments::NotMBit::invert :: unsigned char invert

## Overview

This structure contains arguments for the NotMBit input function.

## Data members

Data member: unsigned int byteAddress
Description: The byte address of the user memory bit.

Data member: unsigned char bitAddress
Description: The bit address of the user memory bit.

Data member: unsigned char invert
Description: If set to 1, the value of the user memory bit will be inverted. If set to 0, the user memory bit is processed normally.
