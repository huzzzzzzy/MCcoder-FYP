# wmx3Api::ApiBufferCondition::ApiBufferConditionArguments::IOOutput

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::ApiBufferCondition::ApiBufferConditionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBufferCondition::ApiBufferConditionArguments::IOOutput
- IOOutput
- ApiBufferConditionArguments_IOOutput
- ApiBufferCondition::ApiBufferConditionArguments::IOOutput
- byteAddress
- bitAddress
- invert

Source pages:
- structwmx3_api_1_1_api_buffer_condition_1_1_api_buffer_condition_arguments_1_1_i_o_output.html
- structwmx3_api_1_1_api_buffer_condition_1_1_api_buffer_condition_arguments_1_1_i_o_output.html

Qualified members:
- wmx3Api::ApiBufferCondition::ApiBufferConditionArguments::IOOutput::byteAddress :: unsigned int byteAddress
- wmx3Api::ApiBufferCondition::ApiBufferConditionArguments::IOOutput::bitAddress :: unsigned char bitAddress
- wmx3Api::ApiBufferCondition::ApiBufferConditionArguments::IOOutput::invert :: unsigned char invert

## Overview

This structure contains arguments for the IOOutput API buffer condition type.

## Data members

Data member: unsigned int byteAddress
Description: The byte address of the I/O output bit.

Data member: unsigned char bitAddress
Description: The bit address of the I/O output bit.

Data member: unsigned char invert
Description: If this value is 0, the condition evaluates to TRUE when the I/O output bit is 1. If this value is 1, the condition evaluates to TRUE when the I/O output bit is 0.
