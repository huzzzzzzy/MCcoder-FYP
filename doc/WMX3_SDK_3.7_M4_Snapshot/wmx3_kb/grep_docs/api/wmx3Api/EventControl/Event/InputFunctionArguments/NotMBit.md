# wmx3Api::EventControl::Event::InputFunctionArguments::NotMBit

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventControl::Event::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::Event::InputFunctionArguments::NotMBit
- NotMBit
- EventControl_Event_InputFunctionArguments_NotMBit
- EventControl::Event::InputFunctionArguments::NotMBit
- byteAddress
- bitAddress
- invert

Source pages:
- structwmx3_api_1_1_event_control_1_1_event_1_1_input_function_arguments_1_1_not_m_bit.html
- structwmx3_api_1_1_event_control_1_1_event_1_1_input_function_arguments_1_1_not_m_bit.html

Qualified members:
- wmx3Api::EventControl::Event::InputFunctionArguments::NotMBit::byteAddress :: unsigned int byteAddress
- wmx3Api::EventControl::Event::InputFunctionArguments::NotMBit::bitAddress :: unsigned char bitAddress
- wmx3Api::EventControl::Event::InputFunctionArguments::NotMBit::invert :: unsigned char invert

## Overview

This structure contains arguments for the NotMBit input function type.

## Data members

Data member: unsigned int byteAddress
Description: The byte address of the user memory bit.

Data member: unsigned char bitAddress
Description: The bit address of the user memory bit.

Data member: unsigned char invert
Description: If set to 1, the value of the user memory bit will be inverted when calculating the event trigger. The input function will trigger the event output when the user memory bit is 1. If set to 0, the user memory bit is processed
normally.
