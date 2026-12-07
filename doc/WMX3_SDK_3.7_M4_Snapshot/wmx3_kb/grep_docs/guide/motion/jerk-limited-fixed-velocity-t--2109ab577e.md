# Jerk-Limited Fixed Velocity T

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Motion Programming Guideline > Basic Motion > Motion Profiles > Jerk-Limited Fixed Velocity T
Scope: programming
Manual version: 3.6u1
Source: _w_m_x_d_o_c__f_u_n_c__m_p_r__j_l_f_v_t.html

## Jerk-Limited Fixed Velocity T

The Jerk-Limited Fixed Velocity T profile is identical to the Jerk-Limited profile, except the profile velocity cannot be reduced to smooth out the extra pulses that do not divide evenly into the profile shape. The extra pulses are instead
appended to the acceleration and deceleration segments with a trapezoidal distribution. See Velocity Adjustment from Extra Pulses .

This profile uses the following profile parameters:

Parameter | Description
Velocity | Maximum velocity
Acc | Maximum acceleration
Dec | Maximum deceleration
Jerk Acc | Maximum acceleration jerk
Jerk Dec | Maximum deceleration jerk
Starting Velocity | Initial velocity
End Velocity | Final velocity
