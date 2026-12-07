# wmx3Api::ApiBufferCondition::ApiBufferConditionArguments::InPos

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::ApiBufferCondition::ApiBufferConditionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBufferCondition::ApiBufferConditionArguments::InPos
- InPos
- ApiBufferConditionArguments_InPos
- ApiBufferCondition::ApiBufferConditionArguments::InPos
- axis
- channel

Source pages:
- structwmx3_api_1_1_api_buffer_condition_1_1_api_buffer_condition_arguments_1_1_in_pos.html
- structwmx3_api_1_1_api_buffer_condition_1_1_api_buffer_condition_arguments_1_1_in_pos.html

Qualified members:
- wmx3Api::ApiBufferCondition::ApiBufferConditionArguments::InPos::axis :: int axis
- wmx3Api::ApiBufferCondition::ApiBufferConditionArguments::InPos::channel :: unsigned int channel

## Overview

This structure contains arguments for the InPos API buffer condition type.

## Data members

Data member: int axis
Description: The axis to monitor.

Data member: unsigned int channel
Description: The in position status channel, between 0 and maxInPosChannel -1. 0 corresponds to In Pos , 1 corresponds to In Pos 2 , and so on.
