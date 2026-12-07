# wmx3Api::Motion::SimulateLinearIntplCommand

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: type
Owner: wmx3Api::Motion

Aliases:
- wmx3Api::Motion::SimulateLinearIntplCommand
- SimulateLinearIntplCommand
- Motion_SimulateLinearIntplCommand
- Motion::SimulateLinearIntplCommand
- linearIntplCommand
- setStartPos
- startPos

Source pages:
- classwmx3_api_1_1_motion_1_1_simulate_linear_intpl_command.html
- classwmx3_api_1_1_motion_1_1_simulate_linear_intpl_command.html

Qualified members:
- wmx3Api::Motion::SimulateLinearIntplCommand::linearIntplCommand :: LinearIntplCommand linearIntplCommand

## Overview

This class contains data for simulating a linear interpolation motion command.

## Data members

Data member: LinearIntplCommand linearIntplCommand
Description: The linear interpolation command to simulate.

Data member: unsigned char setStartPos [ constants::maxAxes ]
Description: If setStartPos[n] is set to 1, the starting position of the nth axis of the linear interpolation command is set to startPos[n] instead of the command position of that axis at the time that the simulation starts. If set to 0,
the starting position is set to the command position of that axis.

Data member: double startPos [ constants::maxAxes ]
Description: The starting position of the nth axis of the linear interpolation command is set to startPos[n] if setStartPos[n] is set to 1.
