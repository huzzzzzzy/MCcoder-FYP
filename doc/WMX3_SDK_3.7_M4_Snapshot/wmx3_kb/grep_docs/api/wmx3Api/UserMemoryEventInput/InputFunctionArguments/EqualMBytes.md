# wmx3Api::UserMemoryEventInput::InputFunctionArguments::EqualMBytes

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::UserMemoryEventInput::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemoryEventInput::InputFunctionArguments::EqualMBytes
- EqualMBytes
- UserMemoryEventInputFunctionArguments_EqualMBytes
- UserMemoryEventInput::InputFunctionArguments::EqualMBytes
- byteAddress
- size
- value
- invert

Source pages:
- structwmx3_api_1_1_user_memory_event_input_1_1_input_function_arguments_1_1_equal_m_bytes.html
- structwmx3_api_1_1_user_memory_event_input_1_1_input_function_arguments_1_1_equal_m_bytes.html

Qualified members:
- wmx3Api::UserMemoryEventInput::InputFunctionArguments::EqualMBytes::byteAddress :: unsigned int byteAddress
- wmx3Api::UserMemoryEventInput::InputFunctionArguments::EqualMBytes::size :: unsigned char size
- wmx3Api::UserMemoryEventInput::InputFunctionArguments::EqualMBytes::value :: unsigned int value
- wmx3Api::UserMemoryEventInput::InputFunctionArguments::EqualMBytes::invert :: unsigned char invert

## Overview

This structure contains arguments for the EqualMBytes input function.

## Data members

Data member: unsigned int byteAddress
Description: The byte address of the user memory data.

Data member: unsigned char size
Description: The size of the user memory data in bytes. 1, 2, or 4 may be specified.

Data member: unsigned int value
Description: The value to compare the user memory data against.

Data member: unsigned char invert
Description: If set to 1, the result of the comparison will be inverted. If set to 0, the comparison is processed normally.
