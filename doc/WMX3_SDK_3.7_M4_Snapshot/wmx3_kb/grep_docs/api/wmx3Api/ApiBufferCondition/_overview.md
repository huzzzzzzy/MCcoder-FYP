# wmx3Api::ApiBufferCondition

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBufferCondition
- ApiBufferCondition
- bufferConditionType
- arg

Source pages:
- classwmx3_api_1_1_api_buffer_condition.html
- classwmx3_api_1_1_api_buffer_condition.html

Qualified members:
- wmx3Api::ApiBufferCondition::bufferConditionType :: ApiBufferConditionType::T bufferConditionType

## Overview

This class contains a condition that is used to control the execution of an API buffer channel.

Nested types:
- ApiBufferConditionArguments

## Data members

Data member: union ApiBufferConditionArguments
Description: This union defines the structs containing arguments for each API buffer condition type. More...

Data member: ApiBufferConditionType::T bufferConditionType
Description: The API buffer condition type. This determines the type of condition.

Data member: union wmx3Api::ApiBufferCondition::ApiBufferConditionArguments arg
Description: Arguments for the API buffer condition.
