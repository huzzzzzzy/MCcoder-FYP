# wmx3Api::PMAxisControl::TorqueProfile

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::PMAxisControl
Manual version: 3.6u1

Aliases:
- wmx3Api::PMAxisControl::TorqueProfile
- TorqueProfile
- axis
- torque
- maxMotorSpeed

Source pages:
- classwmx3_api_1_1_p_m_axis_control_1_1_torque_profile.html
- classwmx3_api_1_1_p_m_axis_control_1_1_torque_profile.html

Qualified members:
- wmx3Api::PMAxisControl::TorqueProfile::axis :: int axis
- wmx3Api::PMAxisControl::TorqueProfile::torque :: long torque
- wmx3Api::PMAxisControl::TorqueProfile::maxMotorSpeed :: long maxMotorSpeed

## Overview

This class contains profile data for a torque command.

## Data members

Data member: int axis
Description: The axis of the motion command.

Data member: long torque
Description: The torque of the motion command, in units of 0.1%. A positive value indicates torque in the positive direction and a negative value indicates torque in the negative direction.

Data member: long maxMotorSpeed
Description: The maximum motor speed to apply, in units of rpm.
