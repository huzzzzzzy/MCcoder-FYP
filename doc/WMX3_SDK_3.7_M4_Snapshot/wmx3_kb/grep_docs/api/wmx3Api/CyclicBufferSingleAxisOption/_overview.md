# wmx3Api::CyclicBufferSingleAxisOption

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::CyclicBufferSingleAxisOption
- CyclicBufferSingleAxisOption
- maxAcc

Source pages:
- classwmx3_api_1_1_cyclic_buffer_single_axis_option.html
- classwmx3_api_1_1_cyclic_buffer_single_axis_option.html

Qualified members:
- wmx3Api::CyclicBufferSingleAxisOption::maxAcc :: double maxAcc

## Overview

This class contains option data for the cyclic buffer for a single axis.

## Data members

Data member: double maxAcc
Description: The maximum acceleration tolerated during the execution of the cyclic position command buffer. If a position command in the buffer would cause the acceleration of the axis to exceed this value, that position command is canceled
and the axis stops using the quick stop deceleration ( Quick Stop Dec ). If 0 is specified, there will be no limit to the acceleration of the axis during the execution of the cyclic position command buffer. The default value when options
are not specified is 0 (no limit).
