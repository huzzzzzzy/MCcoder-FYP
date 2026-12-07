# wmx3Api::Motion::SimulatePosCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::SimulatePosCommand
- SimulatePosCommand
- Motion_SimulatePosCommand
- Motion::SimulatePosCommand
- posCommand
- setStartPos
- startPos

Source pages:
- classwmx3_api_1_1_motion_1_1_simulate_pos_command.html
- classwmx3_api_1_1_motion_1_1_simulate_pos_command.html

Qualified members:
- wmx3Api::Motion::SimulatePosCommand::posCommand :: PosCommand posCommand
- wmx3Api::Motion::SimulatePosCommand::setStartPos :: unsigned char setStartPos
- wmx3Api::Motion::SimulatePosCommand::startPos :: double startPos

## Overview

This class contains data for simulating a single axis position command.

## Data members

Data member: PosCommand posCommand
Description: The position command to simulate.

Data member: unsigned char setStartPos
Description: If set to 1, the starting position is set to startPos instead of the command position of the axis at the time that the simulation starts. If set to 0, the starting position is set to the command position of the axis.

Data member: double startPos
Description: If setStartPos is 1, the starting position of the axis is set to this value.
