# Jerk Ratio Fixed Velocity S

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Basic Motion > Motion Profiles > Jerk Ratio Fixed Velocity S
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__m_p_r__j_r_t_f_v_s.html

## Jerk Ratio Fixed Velocity S

The Jerk Ratio Fixed Velocity S profile is identical to the Jerk Ratio profile, except the profile velocity cannot be reduced to smooth out the extra pulses that do not divide evenly into the profile shape. The extra pulses are instead
appended to the acceleration and deceleration segments with a sinusoidal distribution. See Velocity Adjustment from Extra Pulses .

This profile uses the following profile parameters:

Parameter | Description
Velocity | Maximum velocity
Acc | Average acceleration
Dec | Average deceleration
Jerk Acc Ratio | Acceleration jerk ratio
Jerk Dec Ratio | Deceleration jerk ratio
Starting Velocity | Initial velocity
End Velocity | Final velocity

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
