# wmx3Api::IOEventInput

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::IOEventInput
- IOEventInput
- IOBit
- NotIOBit
- OrIOBit
- AndIOBit
- XorIOBit
- NandIOBit
- NorIOBit
- XnorIOBit
- DelayIOBit
- EqualIOBytes
- GreaterIOBytes
- LessIOBytes
- inputFunction
- input

Source pages:
- classwmx3_api_1_1_io_event_input.html
- classwmx3_api_1_1_io_event_input.html
- classwmx3_api_1_1_io_event_input.html

Qualified members:
- wmx3Api::IOEventInput::inputFunction :: IOEventInputType inputFunction

Enum values:
- wmx3Api::IOEventInput::IOEventInputType::IOBit
- wmx3Api::IOEventInput::IOEventInputType::NotIOBit
- wmx3Api::IOEventInput::OrIOBit
- wmx3Api::IOEventInput::AndIOBit
- wmx3Api::IOEventInput::XorIOBit
- wmx3Api::IOEventInput::NandIOBit
- wmx3Api::IOEventInput::NorIOBit
- wmx3Api::IOEventInput::XnorIOBit
- wmx3Api::IOEventInput::DelayIOBit
- wmx3Api::IOEventInput::EqualIOBytes
- wmx3Api::IOEventInput::GreaterIOBytes
- wmx3Api::IOEventInput::LessIOBytes

## Overview

This class defines event input functions that can be processed by the IO module. Also see I/O Inputs .

Inheritance diagram for IOEventInput:

Nested types:
- InputFunctionArguments

## Data members

Data member: union InputFunctionArguments
Description: This union defines the structs containing arguments for each input function. More...

Data member: IOEventInputType inputFunction
Description: Specifies the event input function.

Data member: union wmx3Api::IOEventInput::InputFunctionArguments input
Description: Specifies the arguments for the event input function.

## Enumerator documentation

Enumerator: wmx3Api::IOEventInput::IOEventInputType::IOBit
Description: The input function triggers the event when the specified I/O bit is 1. The parameters for this input function are specified in the IOBit structure of input .

Enumerator: wmx3Api::IOEventInput::IOEventInputType::NotIOBit
Description: The input function triggers the event when the specified I/O bit is 0. The parameters for this input function are specified in the NotIOBit structure of input .

Enumerator: wmx3Api::IOEventInput::OrIOBit
Description: The input function triggers the event when either of the two specified I/O bits is 1. The parameters for this input function are specified in the OrIOBit structure of input .

Enumerator: wmx3Api::IOEventInput::AndIOBit
Description: The input function triggers the event when both of the two specified I/O bits is 1. The parameters for this input function are specified in the AndIOBit structure of input .

Enumerator: wmx3Api::IOEventInput::XorIOBit
Description: The input function triggers the event when one but not both of the specified I/O bits is 1 (this input function implements an exclusive-or logic). The parameters for this input function are specified in the XorIOBit structure
of input .

Enumerator: wmx3Api::IOEventInput::NandIOBit
Description: The input function triggers the event when not both of the two specified I/O bits is 1. The parameters for this input function are specified in the NandIOBit structure of input .

Enumerator: wmx3Api::IOEventInput::NorIOBit
Description: The input function triggers the event when neither of the two specified I/O bits is 1. The parameters for this input function are specified in the NorIOBit structure of input .

Enumerator: wmx3Api::IOEventInput::XnorIOBit
Description: The input function triggers the event when both of the specified I/O bits are 1 or both of the specified I/O bits are 0 (this input function implements a not exclusive-or logic). The parameters for this input function are
specified in the XnorIOBit structure of input .

Enumerator: wmx3Api::IOEventInput::DelayIOBit
Description: The input function triggers the event after the specified I/O bit remains 1 continuously for the specified time. The parameters for this input function are specified in the DelayIOBit structure of input .

Enumerator: wmx3Api::IOEventInput::EqualIOBytes
Description: The input function triggers the event when the specified I/O data is equal to the specified value. The parameters for this input function are specified in the EqualIOBytes structure of input .

Enumerator: wmx3Api::IOEventInput::GreaterIOBytes
Description: The input function triggers the event when the specified I/O data is greater than the specified value. The parameters for this input function are specified in the GreaterIOBytes structure of input .

Enumerator: wmx3Api::IOEventInput::LessIOBytes
Description: The input function triggers the event when the specified I/O data is less than the specified value. The parameters for this input function are specified in the LessIOBytes structure of input .

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
