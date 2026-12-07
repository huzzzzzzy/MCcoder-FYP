# wmx3Api::UserMemoryEventInput

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemoryEventInput
- UserMemoryEventInput
- MBit
- NotMBit
- OrMBit
- AndMBit
- XorMBit
- NandMBit
- NorMBit
- XnorMBit
- DelayMBit
- EqualMBytes
- GreaterMBytes
- LessMBytes
- inputFunction
- input

Source pages:
- classwmx3_api_1_1_user_memory_event_input.html
- classwmx3_api_1_1_user_memory_event_input.html
- classwmx3_api_1_1_user_memory_event_input.html

Qualified members:
- wmx3Api::UserMemoryEventInput::inputFunction :: UserMemoryEventInputType inputFunction

Enum values:
- wmx3Api::UserMemoryEventInput::MBit
- wmx3Api::UserMemoryEventInput::NotMBit
- wmx3Api::UserMemoryEventInput::OrMBit
- wmx3Api::UserMemoryEventInput::AndMBit
- wmx3Api::UserMemoryEventInput::XorMBit
- wmx3Api::UserMemoryEventInput::NandMBit
- wmx3Api::UserMemoryEventInput::NorMBit
- wmx3Api::UserMemoryEventInput::XnorMBit
- wmx3Api::UserMemoryEventInput::DelayMBit
- wmx3Api::UserMemoryEventInput::EqualMBytes
- wmx3Api::UserMemoryEventInput::GreaterMBytes
- wmx3Api::UserMemoryEventInput::LessMBytes

## Overview

This class defines event input functions that can be processed by the UserMemory module. Also see User Memory Inputs .

Inheritance diagram for UserMemoryEventInput:

Nested types:
- InputFunctionArguments

## Data members

Data member: union InputFunctionArguments
Description: This union defines the structs containing arguments for each input function. More...

Data member: UserMemoryEventInputType inputFunction
Description: Specifies the event input function.

Data member: union wmx3Api::UserMemoryEventInput::InputFunctionArguments input
Description: Specifies the arguments for the event input function.

## Enumerator documentation

Enumerator: wmx3Api::UserMemoryEventInput::MBit
Description: The input function triggers the event when the specified user memory bit is 1. The parameters for this input function are specified in the MBit structure of input .

Enumerator: wmx3Api::UserMemoryEventInput::NotMBit
Description: The input function triggers the event when the specified user memory bit is 0. The parameters for this input function are specified in the NotMBit structure of input .

Enumerator: wmx3Api::UserMemoryEventInput::OrMBit
Description: The input function triggers the event when either of the two specified user memory bits is 1. The parameters for this input function are specified in the OrMBit structure of input .

Enumerator: wmx3Api::UserMemoryEventInput::AndMBit
Description: The input function triggers the event when both of the two specified user memory bits is 1. The parameters for this input function are specified in the AndMBit structure of input .

Enumerator: wmx3Api::UserMemoryEventInput::XorMBit
Description: The input function triggers the event when one but not both of the specified user memory bits is 1 (this input function implements an exclusive-or logic). The parameters for this input function are specified in the XorMBit
structure of input .

Enumerator: wmx3Api::UserMemoryEventInput::NandMBit
Description: The input function triggers the event when not both of the two specified user memory bits is 1. The parameters for this input function are specified in the NandMBit structure of input .

Enumerator: wmx3Api::UserMemoryEventInput::NorMBit
Description: The input function triggers the event when neither of the two specified user memory bits is 1. The parameters for this input function are specified in the NorMBit structure of input .

Enumerator: wmx3Api::UserMemoryEventInput::XnorMBit
Description: The input function triggers the event when both of the specified user memory bits are 1 or both of the specified user memory bits are 0 (this input function implements a not exclusive-or logic). The parameters for this input
function are specified in the XnorMBit structure of input .

Enumerator: wmx3Api::UserMemoryEventInput::DelayMBit
Description: The input function triggers the event after the specified user memory bit remains 1 continuously for the specified time. The parameters for this input function are specified in the DelayMBit structure of input .

Enumerator: wmx3Api::UserMemoryEventInput::EqualMBytes
Description: The input function triggers the event when the specified user memory data is equal to the specified value. The parameters for this input function are specified in the EqualMBytes structure of input .

Enumerator: wmx3Api::UserMemoryEventInput::GreaterMBytes
Description: The input function triggers the event when the specified user memory data is greater than the specified value. The parameters for this input function are specified in the GreaterMBytes structure of input .

Enumerator: wmx3Api::UserMemoryEventInput::LessMBytes
Description: The input function triggers the event when the specified user memory data is less than the specified value. The parameters for this input function are specified in the LessMBytes structure of input .
