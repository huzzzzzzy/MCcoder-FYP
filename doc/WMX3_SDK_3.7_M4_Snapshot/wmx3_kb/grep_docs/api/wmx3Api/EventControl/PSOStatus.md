# wmx3Api::EventControl::PSOStatus

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::PSOStatus
- PSOStatus
- EventControl_PSOStatus
- EventControl::PSOStatus
- enabled
- active
- activeDataIndex
- output

Source pages:
- classwmx3_api_1_1_event_control_1_1_p_s_o_status.html
- classwmx3_api_1_1_event_control_1_1_p_s_o_status.html

Qualified members:
- wmx3Api::EventControl::PSOStatus::enabled :: unsigned char enabled
- wmx3Api::EventControl::PSOStatus::active :: unsigned char active
- wmx3Api::EventControl::PSOStatus::activeDataIndex :: int activeDataIndex
- wmx3Api::EventControl::PSOStatus::output :: PSOOutput output

## Overview

This class contains the current status of a position synchronous output channel.

## Data members

Data member: unsigned char enabled
Description: 0: PSO channel is disabled, 1: PSO channel is enabled.

Data member: unsigned char active
Description: Whether the output was set to 1 or 0 by the PSO channel during this communication cycle. 0: The output was set to 0 (the PSO comparison yielded false and the minimum duration has elapsed). 1: The output was set to 1 (the PSO
comparison yielded true or the PSO comparison yielded false but the minimum duration has not elapsed). If the invert option is set to 1, this value will contain 0 when the output is 1 and 1 when the output is 0.

Data member: int activeDataIndex
Description: This value contains the index of the PSO data point for which the PSO comparison last yielded true. If there have been no PSO data points for which the PSO comparison yielded true since the PSO channel was enabled, this value
contains 0. If there are multiple PSO data points for which the PSO comparison yields true in the same cycle (for example, the MoreThan and LessThan comparison types will often have multiple PSO data points that are greater than or less
than the source), this value will contain the smallest index among them. The index of the data points are assigned from 0 after the data points are sorted in ascending order. If the SetPSOIntervalData function is used to set the data
points, the index of the data points are assigned from 1 instead (each data point is calculated as [p = rangeStart + n*interval] , where n is the index of that data point). If the SetPSOIntervalData function is used to set the data points
and there are multiple PSO data points for which the PSO comparison yields true in the same cycle, this value will contain the index of the data point nearest to the source from among them.

Data member: PSOOutput output
Description: The output of the PSO channel as defined by the SetPSOConfig function. The output is set to 1 or 0 depending on the result of the PSO comparison.

## SDK 3.7 项目用法

- [pso](../../../guide/sdk37-compat/pso.md)
