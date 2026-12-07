# wmx3Api::Motion::LinearIntplCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::LinearIntplCommand
- LinearIntplCommand
- Motion_LinearIntplCommand
- Motion::LinearIntplCommand
- axisCount
- axis
- target
- maxVelocity
- maxAcc
- maxDec
- maxJerkAcc
- maxJerkDec
- profile

Source pages:
- classwmx3_api_1_1_motion_1_1_linear_intpl_command.html
- classwmx3_api_1_1_motion_1_1_linear_intpl_command.html

Qualified members:
- wmx3Api::Motion::LinearIntplCommand::axisCount :: unsigned int axisCount
- wmx3Api::Motion::LinearIntplCommand::profile :: Profile profile

## Overview

This class contains data for a linear interpolation motion command.

## Data members

Data member: unsigned int axisCount
Description: The number of axes in the motion command. This value must be 1 or greater.

Data member: int axis [ constants::maxAxes ]
Description: The axes of the motion command. The axis numbers are specified in the first axisCount indices.

Data member: double target [ constants::maxAxes ]
Description: The target positions of the motion command, specified in the first axisCount indices. Each index corresponds to the axis specified in the same index of the axis array.

Data member: double maxVelocity [ constants::maxAxes ]
Description: The maximum velocities of each axis, specified in the first axisCount indices. Each index correponds to the axis specified in the same index of the axis array. The effects of this value depend on the Linear Intpl Profile Calc
Mode parameter of the first interpolating axis (axis[0]).

Data member: double maxAcc [ constants::maxAxes ]
Description: The maximum accelerations of each axis, specified in the first axisCount indices. Each index corresponds to the axis specified in the same index of the axis array. The effects of this value depend on the Linear Intpl Profile
Calc Mode parameter of the first interpolating axis (axis[0]).

Data member: double maxDec [ constants::maxAxes ]
Description: The maximum decelerations of each axis, specified in the first axisCount indices. Each index corresponds to the axis specified in the same index of the axis array. The effects of this value depend on the Linear Intpl Profile
Calc Mode parameter of the first interpolating axis (axis[0]).

Data member: double maxJerkAcc [ constants::maxAxes ]
Description: The maximum acceleration jerks of each axis, specified in the first axisCount indices. Each index corresponds to the axis specified in the same index of the axis array. The effects of this value depend on the Linear Intpl
Profile Calc Mode parameter of the first interpolating axis (axis[0]).

Data member: double maxJerkDec [ constants::maxAxes ]
Description: The maximum deceleration jerks of each axis, specified in the first axisCount indices. Each index corresponds to the axis specified in the same index of the axis array. The effects of this value depend on the Linear Intpl
Profile Calc Mode parameter of the first interpolating axis (axis[0]).

Data member: Profile profile
Description: The profile of the motion command. The interpolation path will follow this profile, adjusted depending on the values specified in maxVelocity, maxAcc, maxDec, maxJerkAcc, and maxJerkDec, along with the value of the Linear Intpl
Profile Calc Mode parameter of the first interpolating axis (axis[0]).
