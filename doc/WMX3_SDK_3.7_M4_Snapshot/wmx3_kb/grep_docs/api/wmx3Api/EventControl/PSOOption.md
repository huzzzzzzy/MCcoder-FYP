# wmx3Api::EventControl::PSOOption

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::PSOOption
- PSOOption
- EventControl_PSOOption
- EventControl::PSOOption
- allowTriggerOnStart

Source pages:
- classwmx3_api_1_1_event_control_1_1_p_s_o_option.html
- classwmx3_api_1_1_event_control_1_1_p_s_o_option.html

Qualified members:
- wmx3Api::EventControl::PSOOption::allowTriggerOnStart :: unsigned char allowTriggerOnStart

## Overview

This class contains options for a position synchronous output channel.

## Data members

Data member: unsigned char allowTriggerOnStart
Description: If this option is set to 1, if the source is within 0.5 user units of any data point on the cycle that position synchronous output is started with the StartPSO function, the PSO comparison immediately yields true. This option
only affects the following comparison types: Equal , PositiveDirection , and NegativeDirection . If this option is set to 0, the PSO comparison will yield false on cycles that the source is not moving (the source value is the same for that
cycle and the previous cycle) for these comparison types. If this option is not specified, it is set to 0 by default.

## SDK 3.7 项目用法

- [pso](../../../guide/sdk37-compat/pso.md)
