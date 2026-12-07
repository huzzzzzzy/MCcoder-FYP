# wmx3Api::ApiBufferCondition::ApiBufferConditionArguments::IOInput

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::ApiBufferCondition::ApiBufferConditionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBufferCondition::ApiBufferConditionArguments::IOInput
- IOInput
- ApiBufferConditionArguments_IOInput
- ApiBufferCondition::ApiBufferConditionArguments::IOInput
- byteAddress
- bitAddress
- invert

Source pages:
- structwmx3_api_1_1_api_buffer_condition_1_1_api_buffer_condition_arguments_1_1_i_o_input.html
- structwmx3_api_1_1_api_buffer_condition_1_1_api_buffer_condition_arguments_1_1_i_o_input.html

Qualified members:
- wmx3Api::ApiBufferCondition::ApiBufferConditionArguments::IOInput::byteAddress :: unsigned int byteAddress
- wmx3Api::ApiBufferCondition::ApiBufferConditionArguments::IOInput::bitAddress :: unsigned char bitAddress
- wmx3Api::ApiBufferCondition::ApiBufferConditionArguments::IOInput::invert :: unsigned char invert

## Overview

This structure contains arguments for the IOInput API buffer condition type.

## Data members

Data member: unsigned int byteAddress
Description: The byte address of the I/O input bit.

Data member: unsigned char bitAddress
Description: The bit address of the I/O input bit.

Data member: unsigned char invert
Description: If this value is 0, the condition evaluates to TRUE when the I/O input bit is 1. If this value is 1, the condition evaluates to TRUE when the I/O input bit is 0.
