# wmx3Api::Torque::TrqCommand

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: type
Owner: wmx3Api::Torque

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
