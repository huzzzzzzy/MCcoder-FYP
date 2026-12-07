# wmx3Api::IOEventOutput::OutputFunctionArguments::SetIOOutBit

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::IOEventOutput::OutputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::IOEventOutput::OutputFunctionArguments::SetIOOutBit
- SetIOOutBit
- OutputFunctionArguments_SetIOOutBit
- IOEventOutput::OutputFunctionArguments::SetIOOutBit
- byteAddress
- bitAddress
- invert
- setOffState

Source pages:
- structwmx3_api_1_1_io_event_output_1_1_output_function_arguments_1_1_set_i_o_out_bit.html
- structwmx3_api_1_1_io_event_output_1_1_output_function_arguments_1_1_set_i_o_out_bit.html

Qualified members:
- wmx3Api::IOEventOutput::OutputFunctionArguments::SetIOOutBit::byteAddress :: unsigned int byteAddress
- wmx3Api::IOEventOutput::OutputFunctionArguments::SetIOOutBit::bitAddress :: unsigned char bitAddress
- wmx3Api::IOEventOutput::OutputFunctionArguments::SetIOOutBit::invert :: unsigned char invert
- wmx3Api::IOEventOutput::OutputFunctionArguments::SetIOOutBit::setOffState :: unsigned char setOffState

## Overview

This structure contains arguments for the SetIOOutBit output function.

## Data members

Data member: unsigned int byteAddress
Description: The byte address of the I/O output bit.

Data member: unsigned char bitAddress
Description: The bit address of the I/O output bit.

Data member: unsigned char invert
Description: If this argument is set to 1, the I/O output bit will be set to 0 when the event is triggered. If this argument is set to 0, the I/O output bit will be set to 1.

Data member: unsigned char setOffState
Description: If this argument is set to 1, in addition to the operation when the event is triggered, the I/O output bit is set to 0 (or to 1 if invert is 1) when the event is not triggered. If this argument is set to 0, no operation is
executed when the event is not triggered.

## SDK 3.7 项目用法

- [io](../../../../guide/sdk37-compat/io.md)
