# wmx3Api::Config::LinearIntplProfileCalcMode

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::LinearIntplProfileCalcMode
- LinearIntplProfileCalcMode
- Config_LinearIntplProfileCalcMode
- Config::LinearIntplProfileCalcMode
- AxisLimit
- MatchSlowestAxis
- MatchFarthestAxis

Source pages:
- classwmx3_api_1_1_config_1_1_linear_intpl_profile_calc_mode.html
- classwmx3_api_1_1_config_1_1_linear_intpl_profile_calc_mode.html

Enum values:
- wmx3Api::Config::LinearIntplProfileCalcMode::AxisLimit
- wmx3Api::Config::LinearIntplProfileCalcMode::MatchSlowestAxis
- wmx3Api::Config::LinearIntplProfileCalcMode::MatchFarthestAxis

## Overview

This enumerator class enumerates the linear interpolation profile calculation modes. This parameter determines how the profile parameters (velocity, acceleration, etc.) for linear interpolation are calculated from the maxVelocity , maxAcc ,
maxDec , maxJerkAcc , and maxJerkDec specified for each interpolating axis.

## Enumerator documentation

Enumerator: wmx3Api::Config::LinearIntplProfileCalcMode::AxisLimit
Description: The maximum profile parameters specified for each axis will become the limits for that axis. The interpolation profile will be such that none of the interpolating axes will exceed any of the limits set for that axis (0 can be
specified to indicate no limit for that axis). In this profile calculation mode, maxVelocity , maxAcc , maxDec , maxJerkAcc , and maxJerkDec can be set to 0 to indicate no limit for that axis. In this profile calculation mode, the velocity
of the profile can be set to 0 as long as at least one axis has a non-zero maxVelocity . The same is true for acc and maxAcc , and dec and maxDec . For profiles that use these parameters, the same is true for jerkAcc and maxJerkAcc , and
jerkDec and maxJerkDec .

Enumerator: wmx3Api::Config::LinearIntplProfileCalcMode::MatchSlowestAxis
Description: The linear interpolation will follow the motion of one of the interpolating axes. That axis will execute motion according to the maximum profile parameters specified for that axis, and the other axes will interpolate. The axis
that will be followed is the one whose motion will cause the interpolation velocity to be the slowest. In this profile calculation mode, maxVelocity , maxAcc , and maxDec must be non-zero for all interpolating axes. For profiles that use
these parameters, the same is true for maxJerkAcc and maxJerkDec . In this profile calculation mode, the velocity , acc , dec , jerkAcc , and jerkDec values of the profile are ignored.

Enumerator: wmx3Api::Config::LinearIntplProfileCalcMode::MatchFarthestAxis
Description: The linear interpolation will follow the motion of one of the interpolating axes. That axis will execute motion according to the maximum profile parameters specified for that axis, and the other axes will interpolate. The axis
that will be followed is the one which is farthest from its target position. In this profile calculation mode, maxVelocity , maxAcc , and maxDec must be non-zero for all interpolating axes. For profiles that use these parameters, the same
is true for maxJerkAcc and maxJerkDec . In this profile calculation mode, the velocity , acc , dec , jerkAcc , and jerkDec values of the profile are ignored.
