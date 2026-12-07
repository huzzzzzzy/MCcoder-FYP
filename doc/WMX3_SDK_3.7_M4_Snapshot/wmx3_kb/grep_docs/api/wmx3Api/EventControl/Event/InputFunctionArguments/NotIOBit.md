# wmx3Api::EventControl::Event::InputFunctionArguments::NotIOBit

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventControl::Event::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::Event::InputFunctionArguments::NotIOBit
- NotIOBit
- EventControl_Event_InputFunctionArguments_NotIOBit
- EventControl::Event::InputFunctionArguments::NotIOBit
- byteAddress
- bitAddress
- invert
- ioSourceType

Source pages:
- structwmx3_api_1_1_event_control_1_1_event_1_1_input_function_arguments_1_1_not_i_o_bit.html
- structwmx3_api_1_1_event_control_1_1_event_1_1_input_function_arguments_1_1_not_i_o_bit.html

Qualified members:
- wmx3Api::EventControl::Event::InputFunctionArguments::NotIOBit::byteAddress :: unsigned int byteAddress
- wmx3Api::EventControl::Event::InputFunctionArguments::NotIOBit::bitAddress :: unsigned char bitAddress
- wmx3Api::EventControl::Event::InputFunctionArguments::NotIOBit::invert :: unsigned char invert
- wmx3Api::EventControl::Event::InputFunctionArguments::NotIOBit::ioSourceType :: IOSourceType::T ioSourceType

## Overview

This structure contains arguments for the NotIOBit input function type.

## Data members

Data member: unsigned int byteAddress
Description: The byte address of the I/O bit.

Data member: unsigned char bitAddress
Description: The bit address of the I/O bit.

Data member: unsigned char invert
Description: If set to 1, the value of the I/O bit will be inverted when calculating the event trigger. The input function will trigger the event output when the I/O bit is 1. If set to 0, the I/O bit is processed normally.

Data member: IOSourceType::T ioSourceType
Description: Determines the source of the I/O (input or output).
