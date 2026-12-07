# wmx3Api::IOEventInput::InputFunctionArguments::DelayIOBit

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::IOEventInput::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::IOEventInput::InputFunctionArguments::DelayIOBit
- DelayIOBit
- IoEventInputFunctionArguments_DelayIOBit
- IOEventInput::InputFunctionArguments::DelayIOBit
- byteAddress
- bitAddress
- invert
- ioSourceType
- delayTime

Source pages:
- structwmx3_api_1_1_io_event_input_1_1_input_function_arguments_1_1_delay_i_o_bit.html
- structwmx3_api_1_1_io_event_input_1_1_input_function_arguments_1_1_delay_i_o_bit.html

Qualified members:
- wmx3Api::IOEventInput::InputFunctionArguments::DelayIOBit::byteAddress :: unsigned int byteAddress
- wmx3Api::IOEventInput::InputFunctionArguments::DelayIOBit::bitAddress :: unsigned char bitAddress
- wmx3Api::IOEventInput::InputFunctionArguments::DelayIOBit::invert :: unsigned char invert
- wmx3Api::IOEventInput::InputFunctionArguments::DelayIOBit::ioSourceType :: IOSourceType::T ioSourceType
- wmx3Api::IOEventInput::InputFunctionArguments::DelayIOBit::delayTime :: unsigned int delayTime

## Overview

This structure contains arguments for the DelayIOBit input function.

## Data members

Data member: unsigned int byteAddress
Description: The byte address of the I/O bit.

Data member: unsigned char bitAddress
Description: The bit address of the I/O bit.

Data member: unsigned char invert
Description: If set to 1, the value of the I/O bit will be inverted. If set to 0, the I/O bit is processed normally.

Data member: IOSourceType::T ioSourceType
Description: Determines the source of the I/O (input or output).

Data member: unsigned int delayTime
Description: The delay time in units of milliseconds.

## SDK 3.7 项目用法

- [io](../../../../guide/sdk37-compat/io.md)
