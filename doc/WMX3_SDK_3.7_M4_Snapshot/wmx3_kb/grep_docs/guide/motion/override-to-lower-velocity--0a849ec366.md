# Override to Lower Velocity

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Motion Programming Guideline > Basic Motion > Override Motion > Override to Lower Velocity
Scope: programming
Manual version: 3.6u1
Source: _w_m_x_d_o_c__f_u_n_c__o_v_r_d__v_e_l.html

## Override to Lower Velocity

If the profile velocity of the override command is less than the current velocity of the axis, the axis will decelerate to the velocity of the override command.

The deceleration parameter of the motion profile ( dec ) is used to decelerate to the profile velocity, and not the acceleration parameter ( acc ).

The following plots show the position, velocity, and acceleration of an override motion command with a smaller profile velocity.
