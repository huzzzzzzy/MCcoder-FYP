# wmx3Api::Torque::TriggerRampTimeTrqCommand

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: type
Owner: wmx3Api::Torque

Aliases:
- wmx3Api::Torque::TriggerRampTimeTrqCommand
- TriggerRampTimeTrqCommand
- axis
- torque
- rampCycleTime
- trigger

Source pages:
- classwmx3_api_1_1_torque_1_1_trigger_ramp_time_trq_command.html
- classwmx3_api_1_1_torque_1_1_trigger_ramp_time_trq_command.html

Qualified members:
- wmx3Api::Torque::TriggerRampTimeTrqCommand::axis :: int axis
- wmx3Api::Torque::TriggerRampTimeTrqCommand::torque :: double torque
- wmx3Api::Torque::TriggerRampTimeTrqCommand::rampCycleTime :: unsigned int rampCycleTime
- wmx3Api::Torque::TriggerRampTimeTrqCommand::trigger :: Trigger trigger

## Overview

This class contains data for a triggered ramp time torque command.

## Data members

Data member: int axis
Description: The axis of the motion command.

Data member: double torque
Description: The torque of the motion command, in units of %. The minimum resolution of torque commands is 0.1%. A positive value indicates torque in the positive direction and a negative value indicates torque in the negative direction.

Data member: unsigned int rampCycleTime
Description: The ramp time in units of cycles.

Data member: Trigger trigger
Description: The trigger condition of the motion command.
