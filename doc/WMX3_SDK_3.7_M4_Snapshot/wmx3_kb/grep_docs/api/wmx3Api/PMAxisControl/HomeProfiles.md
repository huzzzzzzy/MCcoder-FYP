# wmx3Api::PMAxisControl::HomeProfiles

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::PMAxisControl
Manual version: 3.6u1

Aliases:
- wmx3Api::PMAxisControl::HomeProfiles
- HomeProfiles
- axisCount
- profiles

Source pages:
- classwmx3_api_1_1_p_m_axis_control_1_1_home_profiles.html
- classwmx3_api_1_1_p_m_axis_control_1_1_home_profiles.html

Qualified members:
- wmx3Api::PMAxisControl::HomeProfiles::axisCount :: int axisCount

## Overview

This class contains profile data for multiple home commands.

## Data members

Data member: int axisCount
Description: The number of axes to command.

Data member: HomeProfile profiles [ constants::maxPMAxes ]
Description: The profiles of the home commands. The first axisCount indices contain the profiles.
