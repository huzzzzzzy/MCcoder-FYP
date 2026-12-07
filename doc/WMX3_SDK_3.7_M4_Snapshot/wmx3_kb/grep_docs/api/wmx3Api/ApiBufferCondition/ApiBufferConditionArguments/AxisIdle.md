# wmx3Api::ApiBufferCondition::ApiBufferConditionArguments::AxisIdle

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::ApiBufferCondition::ApiBufferConditionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBufferCondition::ApiBufferConditionArguments::AxisIdle
- AxisIdle
- ApiBufferConditionArguments_AxisIdle
- ApiBufferCondition::ApiBufferConditionArguments::AxisIdle
- axisCount
- axis

Source pages:
- structwmx3_api_1_1_api_buffer_condition_1_1_api_buffer_condition_arguments_1_1_axis_idle.html
- structwmx3_api_1_1_api_buffer_condition_1_1_api_buffer_condition_arguments_1_1_axis_idle.html

Qualified members:
- wmx3Api::ApiBufferCondition::ApiBufferConditionArguments::AxisIdle::axisCount :: unsigned int axisCount

## Overview

This structure contains arguments for the AxisIdle API buffer condition type.

## Data members

Data member: unsigned int axisCount
Description: The number of axes to monitor. The first axisCount indices in the axis array should contain the axis numbers of the axes to monitor.

Data member: int axis [ constants::maxAxes ]
Description: An array containing the axis numbers of the axes to monitor. The first axisCount indices should contain the axis numbers.
