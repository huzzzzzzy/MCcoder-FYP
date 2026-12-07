# wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::NotIOBit

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::NotIOBit
- NotIOBit
- TriggerEventInputFunctionArguments_NotIOBit
- TriggerEvent::TriggerEventInputFunctionArguments::NotIOBit
- byteAddress
- bitAddress
- invert
- ioSourceType

Source pages:
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_not_i_o_bit.html
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_not_i_o_bit.html

Qualified members:
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::NotIOBit::byteAddress :: unsigned int byteAddress
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::NotIOBit::bitAddress :: unsigned char bitAddress
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::NotIOBit::invert :: unsigned char invert
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::NotIOBit::ioSourceType :: IOSourceType::T ioSourceType

## Overview

This structure contains arguments for the NotIOBit input function type.

## Data members

Data member: unsigned int byteAddress
Description: The byte address of the I/O bit.

Data member: unsigned char bitAddress
Description: The bit address of the I/O bit.

Data member: unsigned char invert
Description: If set to 1, the value of the I/O bit will be inverted when evaluating the condition. In this case, the condition will be TRUE when the I/O bit is 1. If set to 0, the I/O bit is processed normally.

Data member: IOSourceType::T ioSourceType
Description: The source of the I/O (input or output).
