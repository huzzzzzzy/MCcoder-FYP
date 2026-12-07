# wmx3Api::EventControl::PSOOutput

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::PSOOutput
- PSOOutput
- EventControl_PSOOutput
- EventControl::PSOOutput
- outputType
- byteAddress
- bitAddress
- invert

Source pages:
- classwmx3_api_1_1_event_control_1_1_p_s_o_output.html
- classwmx3_api_1_1_event_control_1_1_p_s_o_output.html

Qualified members:
- wmx3Api::EventControl::PSOOutput::outputType :: PSOOutputType::T outputType
- wmx3Api::EventControl::PSOOutput::byteAddress :: unsigned int byteAddress
- wmx3Api::EventControl::PSOOutput::bitAddress :: unsigned char bitAddress
- wmx3Api::EventControl::PSOOutput::invert :: unsigned char invert

## Overview

This class describes the output for position synchronous output.

## Data members

Data member: PSOOutputType::T outputType
Description: The type of output.

Data member: unsigned int byteAddress
Description: The byte address of the output.

Data member: unsigned char bitAddress
Description: The bit address of the output.

Data member: unsigned char invert
Description: If this value is set to 0, the output will be set to 1 when the PSO comparison yields true and 0 otherwise. If this value is set to 1, the output will be set to 0 when the PSO comparison yields true and 1 otherwise.

## SDK 3.7 项目用法

- [pso](../../../guide/sdk37-compat/pso.md)
