# wmx3Api::Torque::RampTimeTrqCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Torque
Manual version: 3.6u1

Aliases:
- wmx3Api::Torque::RampTimeTrqCommand
- RampTimeTrqCommand
- axis
- torque
- rampCycleTime

Source pages:
- classwmx3_api_1_1_torque_1_1_ramp_time_trq_command.html
- classwmx3_api_1_1_torque_1_1_ramp_time_trq_command.html

Qualified members:
- wmx3Api::Torque::RampTimeTrqCommand::axis :: int axis
- wmx3Api::Torque::RampTimeTrqCommand::torque :: double torque
- wmx3Api::Torque::RampTimeTrqCommand::rampCycleTime :: unsigned int rampCycleTime

## Overview

This class contains data for a ramp time torque command.

## Data members

Data member: int axis
Description: The axis of the motion command.

Data member: double torque
Description: The torque of the motion command, in units of %. The minimum resolution of torque commands is 0.1%. A positive value indicates torque in the positive direction and a negative value indicates torque in the negative direction.

Data member: unsigned int rampCycleTime
Description: The ramp time in units of cycles.
