# wmx3Api::UserMemoryEventInput::InputFunctionArguments::XnorMBit

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::UserMemoryEventInput::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemoryEventInput::InputFunctionArguments::XnorMBit
- XnorMBit
- UserMemoryEventInputFunctionArguments_XnorMBit
- UserMemoryEventInput::InputFunctionArguments::XnorMBit
- byteAddress
- bitAddress
- invert

Source pages:
- structwmx3_api_1_1_user_memory_event_input_1_1_input_function_arguments_1_1_xnor_m_bit.html
- structwmx3_api_1_1_user_memory_event_input_1_1_input_function_arguments_1_1_xnor_m_bit.html

## Overview

This structure contains arguments for the XnorMBit input function.

## Data members

Data member: unsigned int byteAddress [2]
Description: The byte addresses of the two user memory bits.

Data member: unsigned char bitAddress [2]
Description: The bit addresses of the two user memory bits.

Data member: unsigned char invert [2]
Description: If set to 1, the value of the user memory bit corresponding to that index will be inverted. If set to 0, that user memory bit is processed normally.
