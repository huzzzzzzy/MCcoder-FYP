# wmx3Api::EventControl::PlannedVelocityStatus

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::PlannedVelocityStatus
- PlannedVelocityStatus
- EventControl_PlannedVelocityStatus
- EventControl::PlannedVelocityStatus
- enabled
- active
- activeDataIndex
- activeVelocityCommand
- axis

Source pages:
- classwmx3_api_1_1_event_control_1_1_planned_velocity_status.html
- classwmx3_api_1_1_event_control_1_1_planned_velocity_status.html

Qualified members:
- wmx3Api::EventControl::PlannedVelocityStatus::enabled :: unsigned char enabled
- wmx3Api::EventControl::PlannedVelocityStatus::active :: unsigned char active
- wmx3Api::EventControl::PlannedVelocityStatus::activeDataIndex :: int activeDataIndex
- wmx3Api::EventControl::PlannedVelocityStatus::activeVelocityCommand :: double activeVelocityCommand
- wmx3Api::EventControl::PlannedVelocityStatus::axis :: int axis

## Overview

This class contains the current status of a planned velocity override channel.

## Data members

Data member: unsigned char enabled
Description: 0: Planned Velocity Override channel is disabled, 1: Planned Velocity Override channel is enabled.

Data member: unsigned char active
Description: Whether the velocity has been overridden by the Planned Velocity Override channel. 0: Velocity was not overridden, 1: Velocity was overridden.

Data member: int activeDataIndex
Description: If "active" is 1, this value contains the index of the Planned Velocity Override data point that caused the velocity to be overridden. If multiple data points caused the velocity to be overridden, this value contains the index
of the data point with the smallest index among them. If "active" is 0, this value contains the index of the Planned Velocity Override data point that last caused the velocity to be overridden.

Data member: double activeVelocityCommand
Description: If "active" is 1, this value contains the velocity that the axis velocity was overridden by. If "active" is 0, this value contains the velocity that the axis velocity was last overridden by. This value will always be equal to
the velocity that is associated with the data point with the index equal to activeDataIndex.

Data member: int axis
Description: The axis of the motion.
