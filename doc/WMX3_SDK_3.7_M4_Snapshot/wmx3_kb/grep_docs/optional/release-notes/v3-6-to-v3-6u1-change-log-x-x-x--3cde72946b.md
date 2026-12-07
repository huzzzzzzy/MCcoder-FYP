# v3.6 to v3.6u1 Change Log (x x, x)

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Release Notes > v3.6 to v3.6u1 Change Log (x x, x)
Scope: release_notes
Manual version: 3.6u1
Source: _w_m_x_d_o_c__r_e_l_e_a_s_e__n_o_t_e_s_3_6_1.html

## v3.6 to v3.6u1 Change Log (x x, x)

Version update by module

Module | Previous version | Latest version
CoreMotion | 3.6.0.0 | 3.6.0.1
Log | 3.6.0.0 | 3.6.0.1
ApiBuffer | 3.6.0.0 | 3.6.0.1
CyclicBuffer | 3.6.0.0 | 3.6.0.1
IO | 3.6.0.0 | 3.6.0.1
Event | 3.6.0.0 | 3.6.0.1
UserMemory | 3.6.0.0 | 3.6.0.1
AdvancedMotion | 3.6.0.0 | 3.6.0.1

Specs Changes

For Sync Homing using Absolute Encoder Mode, adjustments have been made to include the encoder value calculated from HomeShiftDistance for the slave's AbsoluteEncoderHomeOffset parameter. Refer to spec change item 17 in v3.6 for further
details. In position command mode, regneration attempt of a trapezoidal profile has been added if a profile generation fails during override (due to parameters, etc.). If the newly generated profile also cannot reach the target, the axis
will switch to idle state, consistent with the previous specification.

Bug Fixes

Addressed an issue where performing homing with the HSOff type while the home switch is on did not execute the movement in the reverse direction. Fixed a problem in Absolute Encoder Mode where homeShiftDistance did not reflect the
homeDirection parameter. Fixed a bug in the SimulatePosAtTime API that caused it to refer to a location that exceeded the appropriate time value by 1 cycle time epoch. Fixed a issue that some profiles (usch as S-Curve) frequently be changed
to trapezoidal profile by item 20 of specification change in v3.6 when running override in position command mode. Fixed a problem with the Path Interpolation with Lookahead feature that does not properly evaluate the angle tolerance of the
path Intl Lookahead configuration when the arrival position of a path segment is the same as the starting position of the preceding path segment Fixed a problem in which the time required for deceleration in the profile of the speed command
and the Jog command (S-Curve, JerkRatio, etc.) is slower than the actual set value. Fixed a problem where the trigger did not work in torque command mode. Fixed an issue with the CmdDistributionEnd and posSet flags maintaining true while
performing motion by PathIntplLookahead Command. These two flags were modified to remain false while performing PathIntplLookahead Command as described in the manual. Fixed a problem in which the state is expressed as Gantry Homing when the
axis, which was slave axis during Gantry Homing was performed in sync mode, is performing normal homing after the synchronous mode was released. Fixed an issue that the homeShiftDistance was included when performing a homing operation with
CurrentPos type in Absolute Encoder Mode.

Manual Update

Added explanations regarding constraints based on motion profile parameters. Refer to Trapezoidal . Included information about RTX support in versions of Visual Studio 2022 v17.7.3 and beyond. Refer to Supported Library and IDE and Tutorial
6-1: Configuring a new C++ project . Added explanations regarding the command position and feedback position according to the gear ratio changes. Refer to Gear Ratio . Added explanations regarding the absolute encoder mode. Refer to
Absolute Encoder Mode .
