# wmx3Api::CyclicBufferSingleAxisCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::CyclicBufferSingleAxisCommand
- CyclicBufferSingleAxisCommand
- type
- command
- intervalCycles

Source pages:
- classwmx3_api_1_1_cyclic_buffer_single_axis_command.html
- classwmx3_api_1_1_cyclic_buffer_single_axis_command.html

Qualified members:
- wmx3Api::CyclicBufferSingleAxisCommand::type :: CyclicBufferCommandType::T type
- wmx3Api::CyclicBufferSingleAxisCommand::command :: double command
- wmx3Api::CyclicBufferSingleAxisCommand::intervalCycles :: unsigned int intervalCycles

## Overview

This class contains the command data for one cycle for the cyclic buffer for a single axis.

## Data members

Data member: CyclicBufferCommandType::T type
Description: The type of position command data. Absolute position commands ( AbsolutePos ) and relative position commands ( RelativePos ) are supported. Absolute position commands are specified in the coordinate system used by WMX3. The
coordinate system may change after homing operations. Relative position commands are specified by the number of user units to move per cycle. A negative value indicates motion in the negative direction.

Data member: double command
Description: The cyclic position command data to append.

Data member: unsigned int intervalCycles
Description: The position command will be executed over this number of cycles. If 0 or 1 is specified, the position command will be executed over one cycle.
