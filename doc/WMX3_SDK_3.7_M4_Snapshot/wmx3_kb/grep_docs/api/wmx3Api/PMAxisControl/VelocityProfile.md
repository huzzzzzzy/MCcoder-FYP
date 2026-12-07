# wmx3Api::PMAxisControl::VelocityProfile

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::PMAxisControl
Manual version: 3.6u1

Aliases:
- wmx3Api::PMAxisControl::VelocityProfile
- VelocityProfile
- axis
- vel
- acc
- dec
- maxTrqLimit

Source pages:
- classwmx3_api_1_1_p_m_axis_control_1_1_velocity_profile.html
- classwmx3_api_1_1_p_m_axis_control_1_1_velocity_profile.html

Qualified members:
- wmx3Api::PMAxisControl::VelocityProfile::axis :: int axis
- wmx3Api::PMAxisControl::VelocityProfile::vel :: long vel
- wmx3Api::PMAxisControl::VelocityProfile::acc :: long acc
- wmx3Api::PMAxisControl::VelocityProfile::dec :: long dec
- wmx3Api::PMAxisControl::VelocityProfile::maxTrqLimit :: long maxTrqLimit

## Overview

This class contains profile data for a velocity command.

## Data members

Data member: int axis
Description: The axis of the motion command.

Data member: long vel
Description: The velocity of the motion command, in pulses per second.

Data member: long acc
Description: The acceleration of the motion command, in pulses per second^2.

Data member: long dec
Description: The deceleration of the motion command, in pulses per second^2.

Data member: long maxTrqLimit
Description: The maximum torque limit to apply, in units of 0.1%.
