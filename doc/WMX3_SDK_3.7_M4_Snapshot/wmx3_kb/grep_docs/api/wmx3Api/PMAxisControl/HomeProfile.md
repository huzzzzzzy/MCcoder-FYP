# wmx3Api::PMAxisControl::HomeProfile

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::PMAxisControl
Manual version: 3.6u1

Aliases:
- wmx3Api::PMAxisControl::HomeProfile
- HomeProfile
- axis
- method
- speedForSwitch
- speedForZero
- acc
- homeOffset

Source pages:
- classwmx3_api_1_1_p_m_axis_control_1_1_home_profile.html
- classwmx3_api_1_1_p_m_axis_control_1_1_home_profile.html

Qualified members:
- wmx3Api::PMAxisControl::HomeProfile::axis :: int axis
- wmx3Api::PMAxisControl::HomeProfile::method :: unsigned char method
- wmx3Api::PMAxisControl::HomeProfile::speedForSwitch :: long speedForSwitch
- wmx3Api::PMAxisControl::HomeProfile::speedForZero :: long speedForZero
- wmx3Api::PMAxisControl::HomeProfile::acc :: long acc
- wmx3Api::PMAxisControl::HomeProfile::homeOffset :: long homeOffset

## Overview

This class contains profile data for a home command.

## Data members

Data member: int axis
Description: The axis to execute homing.

Data member: unsigned char method
Description: The homing method.

Data member: long speedForSwitch
Description: The velocity when searching for the switch, in units of pulses per second.

Data member: long speedForZero
Description: The velocity when searching for the zero, in units of pulses per second.

Data member: long acc
Description: The acceleration for homing, in units of pulses per second^2.

Data member: long homeOffset
Description: The home offset.
