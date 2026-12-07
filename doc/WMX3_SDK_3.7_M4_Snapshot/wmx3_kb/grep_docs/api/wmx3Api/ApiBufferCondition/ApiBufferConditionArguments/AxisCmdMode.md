# wmx3Api::ApiBufferCondition::ApiBufferConditionArguments::AxisCmdMode

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::ApiBufferCondition::ApiBufferConditionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBufferCondition::ApiBufferConditionArguments::AxisCmdMode
- AxisCmdMode
- axis
- axisCommandMode
- useFeedback

Source pages:
- structwmx3_api_1_1_api_buffer_condition_1_1_api_buffer_condition_arguments_1_1_axis_cmd_mode.html
- structwmx3_api_1_1_api_buffer_condition_1_1_api_buffer_condition_arguments_1_1_axis_cmd_mode.html

Qualified members:
- wmx3Api::ApiBufferCondition::ApiBufferConditionArguments::AxisCmdMode::axis :: int axis
- wmx3Api::ApiBufferCondition::ApiBufferConditionArguments::AxisCmdMode::axisCommandMode :: AxisCommandMode::T axisCommandMode
- wmx3Api::ApiBufferCondition::ApiBufferConditionArguments::AxisCmdMode::useFeedback :: unsigned char useFeedback

## Overview

This structure contains arguments for the AxisCmdMode API buffer condition type.

## Data members

Data member: int axis
Description: The axis to monitor.

Data member: AxisCommandMode::T axisCommandMode
Description: The AxisCommandMode for which the condition evaluates to TRUE.

Data member: unsigned char useFeedback
Description: If 0, the value of the Axis Command Mode status will be monitored. If 1, the value of the Axis Command Mode Feedback status will be monitored.
