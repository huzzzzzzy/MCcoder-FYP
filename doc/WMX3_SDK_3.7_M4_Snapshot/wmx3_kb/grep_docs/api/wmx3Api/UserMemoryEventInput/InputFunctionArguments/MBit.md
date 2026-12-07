# wmx3Api::UserMemoryEventInput::InputFunctionArguments::MBit

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::UserMemoryEventInput::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemoryEventInput::InputFunctionArguments::MBit
- MBit
- UserMemoryEventInputFunctionArguments_MBit
- UserMemoryEventInput::InputFunctionArguments::MBit
- byteAddress
- bitAddress
- invert

Source pages:
- structwmx3_api_1_1_user_memory_event_input_1_1_input_function_arguments_1_1_m_bit.html
- structwmx3_api_1_1_user_memory_event_input_1_1_input_function_arguments_1_1_m_bit.html

Qualified members:
- wmx3Api::UserMemoryEventInput::InputFunctionArguments::MBit::byteAddress :: unsigned int byteAddress
- wmx3Api::UserMemoryEventInput::InputFunctionArguments::MBit::bitAddress :: unsigned char bitAddress
- wmx3Api::UserMemoryEventInput::InputFunctionArguments::MBit::invert :: unsigned char invert

## Overview

This structure contains arguments for the MBit input function.

## Data members

Data member: unsigned int byteAddress
Description: The byte address of the user memory bit.

Data member: unsigned char bitAddress
Description: The bit address of the user memory bit.

Data member: unsigned char invert
Description: If set to 1, the value of the user memory bit will be inverted. If set to 0, the user memory bit is processed normally.
