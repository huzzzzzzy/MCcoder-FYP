# wmx3Api::EventControl::Event::InputFunctionArguments::DelayMBit

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventControl::Event::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::Event::InputFunctionArguments::DelayMBit
- DelayMBit
- EventControl_Event_InputFunctionArguments_DelayMBit
- EventControl::Event::InputFunctionArguments::DelayMBit
- byteAddress
- bitAddress
- invert
- delayTime

Source pages:
- structwmx3_api_1_1_event_control_1_1_event_1_1_input_function_arguments_1_1_delay_m_bit.html
- structwmx3_api_1_1_event_control_1_1_event_1_1_input_function_arguments_1_1_delay_m_bit.html

Qualified members:
- wmx3Api::EventControl::Event::InputFunctionArguments::DelayMBit::byteAddress :: unsigned int byteAddress
- wmx3Api::EventControl::Event::InputFunctionArguments::DelayMBit::bitAddress :: unsigned char bitAddress
- wmx3Api::EventControl::Event::InputFunctionArguments::DelayMBit::invert :: unsigned char invert
- wmx3Api::EventControl::Event::InputFunctionArguments::DelayMBit::delayTime :: unsigned int delayTime

## Overview

This structure contains arguments for the DelayMBit input function type.

## Data members

Data member: unsigned int byteAddress
Description: The byte address of the user memory bit.

Data member: unsigned char bitAddress
Description: The bit address of the user memory bit.

Data member: unsigned char invert
Description: If set to 1, the value of the user memory bit will be inverted when calculating the event trigger. The input function will trigger the event output when the user memory bit is continuously 0 for the specified period of time. If
set to 0, the user memory bit is processed normally.

Data member: unsigned int delayTime
Description: The delay time in units of milliseconds.
