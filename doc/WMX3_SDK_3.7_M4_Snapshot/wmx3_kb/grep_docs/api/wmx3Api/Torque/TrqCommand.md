# wmx3Api::Torque::TrqCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Torque
Manual version: 3.6u1

Aliases:
- wmx3Api::Torque::TrqCommand
- TrqCommand
- Torque_TrqCommand
- Torque::TrqCommand
- axis
- torque

Source pages:
- classwmx3_api_1_1_torque_1_1_trq_command.html
- classwmx3_api_1_1_torque_1_1_trq_command.html

Qualified members:
- wmx3Api::Torque::TrqCommand::axis :: int axis
- wmx3Api::Torque::TrqCommand::torque :: double torque

## Overview

This class contains data for a torque command.

## Data members

Data member: int axis
Description: The axis of the motion command.

Data member: double torque
Description: The torque of the motion command, in units of %. The minimum resolution of torque commands is 0.1%. A positive value indicates torque in the positive direction and a negative value indicates torque in the negative direction.
