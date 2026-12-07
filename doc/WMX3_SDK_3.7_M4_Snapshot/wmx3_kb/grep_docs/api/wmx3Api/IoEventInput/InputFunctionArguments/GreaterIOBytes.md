# wmx3Api::IOEventInput::InputFunctionArguments::GreaterIOBytes

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::IOEventInput::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::IOEventInput::InputFunctionArguments::GreaterIOBytes
- GreaterIOBytes
- IoEventInputFunctionArguments_GreaterIOBytes
- IOEventInput::InputFunctionArguments::GreaterIOBytes
- byteAddress
- size
- isSigned
- value
- invert
- ioSourceType

Source pages:
- structwmx3_api_1_1_io_event_input_1_1_input_function_arguments_1_1_greater_i_o_bytes.html
- structwmx3_api_1_1_io_event_input_1_1_input_function_arguments_1_1_greater_i_o_bytes.html

Qualified members:
- wmx3Api::IOEventInput::InputFunctionArguments::GreaterIOBytes::byteAddress :: unsigned int byteAddress
- wmx3Api::IOEventInput::InputFunctionArguments::GreaterIOBytes::size :: unsigned char size
- wmx3Api::IOEventInput::InputFunctionArguments::GreaterIOBytes::isSigned :: unsigned char isSigned
- wmx3Api::IOEventInput::InputFunctionArguments::GreaterIOBytes::value :: unsigned int value
- wmx3Api::IOEventInput::InputFunctionArguments::GreaterIOBytes::invert :: unsigned char invert
- wmx3Api::IOEventInput::InputFunctionArguments::GreaterIOBytes::ioSourceType :: IOSourceType::T ioSourceType

## Overview

This structure contains arguments for the GreaterIOBytes input function.

## Data members

Data member: unsigned int byteAddress
Description: The byte address of the I/O data.

Data member: unsigned char size
Description: The size of the I/O data in bytes. 1, 2, or 4 may be specified.

Data member: unsigned char isSigned
Description: If set to 1, the I/O data and value are considered signed values. For example, if size is 1, then 0xFF is considered as -1. value is considered to be 4 bytes regardless of size (for example, 0xFFFFFFFF is considered as -1). If
set to 0, the I/O data and value are considered unsigned values. For example, if size is 1, then 0xFF is considered as 255. value is considered to be 4 bytes regardless of size (for example, 0xFFFFFFFF is considered as 4294967295).

Data member: unsigned int value
Description: The value to compare the I/O data against.

Data member: unsigned char invert
Description: If set to 1, the result of the comparison will be inverted. If set to 0, the comparison is processed normally.

Data member: IOSourceType::T ioSourceType
Description: Determines the source of the I/O (input or output).

## SDK 3.7 项目用法

- [io](../../../../guide/sdk37-compat/io.md)
