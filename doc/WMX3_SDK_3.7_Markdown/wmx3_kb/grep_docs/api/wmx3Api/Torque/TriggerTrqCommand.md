# wmx3Api::Torque::TriggerTrqCommand

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: type
Owner: wmx3Api::Torque

Aliases:
- wmx3Api::Torque::TriggerTrqCommand
- TriggerTrqCommand
- Torque_TriggerTrqCommand
- Torque::TriggerTrqCommand
- axis
- torque
- trigger

Source pages:
- classwmx3_api_1_1_torque_1_1_trigger_trq_command.html
- classwmx3_api_1_1_torque_1_1_trigger_trq_command.html

Qualified members:
- wmx3Api::Torque::TriggerTrqCommand::axis :: int axis
- wmx3Api::Torque::TriggerTrqCommand::torque :: double torque
- wmx3Api::Torque::TriggerTrqCommand::trigger :: Trigger trigger

## Overview

This class contains data for a triggered torque command.

## Data members

Data member: int axis
Description: The axis of the motion command.

Data member: double torque
Description: The torque of the motion command, in units of %. The minimum resolution of torque commands is 0.1%. A positive value indicates torque in the positive direction and a negative value indicates torque in the negative direction.

Data member: Trigger trigger
Description: The trigger condition of the motion command.
