# wmx3Api::UserMemoryEventInput::InputFunctionArguments::GreaterMBytes

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::UserMemoryEventInput::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemoryEventInput::InputFunctionArguments::GreaterMBytes
- GreaterMBytes
- UserMemoryEventInputFunctionArguments_GreaterMBytes
- UserMemoryEventInput::InputFunctionArguments::GreaterMBytes
- byteAddress
- size
- isSigned
- value
- invert

Source pages:
- structwmx3_api_1_1_user_memory_event_input_1_1_input_function_arguments_1_1_greater_m_bytes.html
- structwmx3_api_1_1_user_memory_event_input_1_1_input_function_arguments_1_1_greater_m_bytes.html

Qualified members:
- wmx3Api::UserMemoryEventInput::InputFunctionArguments::GreaterMBytes::byteAddress :: unsigned int byteAddress
- wmx3Api::UserMemoryEventInput::InputFunctionArguments::GreaterMBytes::size :: unsigned char size
- wmx3Api::UserMemoryEventInput::InputFunctionArguments::GreaterMBytes::isSigned :: unsigned char isSigned
- wmx3Api::UserMemoryEventInput::InputFunctionArguments::GreaterMBytes::value :: unsigned int value
- wmx3Api::UserMemoryEventInput::InputFunctionArguments::GreaterMBytes::invert :: unsigned char invert

## Overview

This structure contains arguments for the GreaterMBytes input function.

## Data members

Data member: unsigned int byteAddress
Description: The byte address of the user memory data.

Data member: unsigned char size
Description: The size of the user memory data in bytes. 1, 2, or 4 may be specified.

Data member: unsigned char isSigned
Description: If set to 1, the user memory data and value are considered signed values. For example, if size is 1, then 0xFF is considered as -1. value is considered to be 4 bytes regardless of size (for example, 0xFFFFFFFF is considered as
-1). If set to 0, the user memory data and value are considered unsigned values. For example, if size is 1, then 0xFF is considered as 255. value is considered to be 4 bytes regardless of size (for example, 0xFFFFFFFF is considered as
4294967295).

Data member: unsigned int value
Description: The value to compare the user memory data against.

Data member: unsigned char invert
Description: If set to 1, the result of the comparison will be inverted. If set to 0, the comparison is processed normally.
