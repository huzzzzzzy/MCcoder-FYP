# wmx3Api::UserMemoryEventOutput::OutputFunctionArguments::SetMBit

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::UserMemoryEventOutput::OutputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemoryEventOutput::OutputFunctionArguments::SetMBit
- SetMBit
- UserMemoryEventOutputFunctionArguments_SetMBit
- UserMemoryEventOutput::OutputFunctionArguments::SetMBit
- byteAddress
- bitAddress
- invert
- setOffState

Source pages:
- structwmx3_api_1_1_user_memory_event_output_1_1_output_function_arguments_1_1_set_m_bit.html
- structwmx3_api_1_1_user_memory_event_output_1_1_output_function_arguments_1_1_set_m_bit.html

Qualified members:
- wmx3Api::UserMemoryEventOutput::OutputFunctionArguments::SetMBit::byteAddress :: unsigned int byteAddress
- wmx3Api::UserMemoryEventOutput::OutputFunctionArguments::SetMBit::bitAddress :: unsigned char bitAddress
- wmx3Api::UserMemoryEventOutput::OutputFunctionArguments::SetMBit::invert :: unsigned char invert
- wmx3Api::UserMemoryEventOutput::OutputFunctionArguments::SetMBit::setOffState :: unsigned char setOffState

## Overview

This structure contains arguments for the SetMBit output function.

## Data members

Data member: unsigned int byteAddress
Description: The byte address of the user memory bit.

Data member: unsigned char bitAddress
Description: The bit address of the user memory bit.

Data member: unsigned char invert
Description: If this argument is set to 1, the user memory bit will be set to 0 when the event is triggered. If this argument is set to 0, the user memory bit will be set to 1.

Data member: unsigned char setOffState
Description: If this argument is set to 1, in addition to the operation when the event is triggered, the user memory bit is set to 0 (or to 1 if invert is 1) when the event is not triggered. If this argument is set to 0, no operation is
executed when the event is not triggered.
