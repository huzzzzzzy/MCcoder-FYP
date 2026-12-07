# wmx3Api::ApiBufferCondition::ApiBufferConditionArguments::UserMemory

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::ApiBufferCondition::ApiBufferConditionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBufferCondition::ApiBufferConditionArguments::UserMemory
- UserMemory
- ApiBufferConditionArguments_UserMemory
- ApiBufferCondition::ApiBufferConditionArguments::UserMemory
- byteAddress
- bitAddress
- invert

Source pages:
- structwmx3_api_1_1_api_buffer_condition_1_1_api_buffer_condition_arguments_1_1_user_memory.html
- structwmx3_api_1_1_api_buffer_condition_1_1_api_buffer_condition_arguments_1_1_user_memory.html

Qualified members:
- wmx3Api::ApiBufferCondition::ApiBufferConditionArguments::UserMemory::byteAddress :: unsigned int byteAddress
- wmx3Api::ApiBufferCondition::ApiBufferConditionArguments::UserMemory::bitAddress :: unsigned char bitAddress
- wmx3Api::ApiBufferCondition::ApiBufferConditionArguments::UserMemory::invert :: unsigned char invert

## Overview

This structure contains arguments for the UserMemory API buffer condition type.

## Data members

Data member: unsigned int byteAddress
Description: The byte address of the user memory bit.

Data member: unsigned char bitAddress
Description: The bit address of the user memory bit.

Data member: unsigned char invert
Description: If this value is 0, the condition evaluates to TRUE when the user memory bit is 1. If this value is 1, the condition evaluates to TRUE when the user memory bit is 0.
