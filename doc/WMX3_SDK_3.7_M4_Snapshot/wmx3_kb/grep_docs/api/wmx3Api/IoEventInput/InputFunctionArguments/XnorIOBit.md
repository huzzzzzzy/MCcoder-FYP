# wmx3Api::IOEventInput::InputFunctionArguments::XnorIOBit

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::IOEventInput::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::IOEventInput::InputFunctionArguments::XnorIOBit
- XnorIOBit
- IoEventInputFunctionArguments_XnorIOBit
- IOEventInput::InputFunctionArguments::XnorIOBit
- byteAddress
- bitAddress
- invert
- ioSourceType

Source pages:
- structwmx3_api_1_1_io_event_input_1_1_input_function_arguments_1_1_xnor_i_o_bit.html
- structwmx3_api_1_1_io_event_input_1_1_input_function_arguments_1_1_xnor_i_o_bit.html

## Overview

This structure contains arguments for the XnorIOBit input function.

## Data members

Data member: unsigned int byteAddress [2]
Description: The byte addresses of the two I/O bits.

Data member: unsigned char bitAddress [2]
Description: The bit addresses of the two I/O bits.

Data member: unsigned char invert [2]
Description: If set to 1, the value of the I/O bit corresponding to that index will be inverted. If set to 0, that I/O bit is processed normally.

Data member: IOSourceType::T ioSourceType [2]
Description: Determines the source of the I/O (input or output) for the I/O bit corresponding to that index.

## SDK 3.7 项目用法

- [io](../../../../guide/sdk37-compat/io.md)
