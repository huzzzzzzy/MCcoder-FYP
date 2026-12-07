# wmx3Api::EventControl::Event::InputFunctionArguments::DelayIOBit

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventControl::Event::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::Event::InputFunctionArguments::DelayIOBit
- DelayIOBit
- EventControl_Event_InputFunctionArguments_DelayIOBit
- EventControl::Event::InputFunctionArguments::DelayIOBit
- byteAddress
- bitAddress
- invert
- ioSourceType
- delayTime

Source pages:
- structwmx3_api_1_1_event_control_1_1_event_1_1_input_function_arguments_1_1_delay_i_o_bit.html
- structwmx3_api_1_1_event_control_1_1_event_1_1_input_function_arguments_1_1_delay_i_o_bit.html

Qualified members:
- wmx3Api::EventControl::Event::InputFunctionArguments::DelayIOBit::byteAddress :: unsigned int byteAddress
- wmx3Api::EventControl::Event::InputFunctionArguments::DelayIOBit::bitAddress :: unsigned char bitAddress
- wmx3Api::EventControl::Event::InputFunctionArguments::DelayIOBit::invert :: unsigned char invert
- wmx3Api::EventControl::Event::InputFunctionArguments::DelayIOBit::ioSourceType :: IOSourceType::T ioSourceType
- wmx3Api::EventControl::Event::InputFunctionArguments::DelayIOBit::delayTime :: unsigned int delayTime

## Overview

This structure contains arguments for the DelayIOBit input function type.

## Data members

Data member: unsigned int byteAddress
Description: The byte address of the I/O bit.

Data member: unsigned char bitAddress
Description: The bit address of the I/O bit.

Data member: unsigned char invert
Description: If set to 1, the value of the I/O bit will be inverted when calculating the event trigger. The input function will trigger the event output when the I/O bit is continuously 0 for the specified period of time. If set to 0, the
I/O bit is processed normally.

Data member: IOSourceType::T ioSourceType
Description: Determines the source of the I/O (input or output).

Data member: unsigned int delayTime
Description: The delay time in units of milliseconds.
